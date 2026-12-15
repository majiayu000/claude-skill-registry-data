"""AutoCAD 2024 + Tianzheng T30 V1. One isolated drawing per job.

Only a live job needs pywin32. Previews and unit tests are platform independent.
"""

import collections
import hashlib
import json
import math
import os
import sys
import time
import uuid
from pathlib import Path

from archplan import prepare_arch
from transform import prepare

INFO = {
    "architecture": ("TArch30V1", ("TArchT30V1",), "tch_siteplan.arx", "建筑"),
    "structure": ("TAsd30V1", ("TAsdT30V1", "TAsdT30V2"), "tch_strucmd.arx", "结构"),
}
IIDS = {
    "TDbWall": "{698D524D-5B02-4F6C-8F83-BDDA9110B6D5}",
    "TDbColumn": "{895C91F7-C4C6-421B-84CF-08E98FD47EBA}",
    "TDbOpening": "{DA04939F-4516-45B0-B4F3-70105DC1A560}",
}


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def output_root():
    """Place each job in a fresh subdirectory of the configured output root."""
    path = os.environ.get("T30_OUTPUT") or Path.home() / "AutoCAD-Drafts"
    return Path(path).expanduser().resolve()


def template_for(kind):
    """Prefer an explicit template over discovering one under T30_ROOT."""
    key = "T30_ARCH_TEMPLATE" if kind == "architecture" else "T30_STRUCT_TEMPLATE"
    if os.environ.get(key):
        template = Path(os.environ[key]).expanduser()
        check(
            template.suffix.lower() == ".dwt" and template.is_file(),
            f"{key} 需要有效的 DWT 模板文件",
        )
        return template.resolve()
    if os.environ.get("T30_ROOT"):
        root = Path(os.environ["T30_ROOT"]).expanduser()
        for folder in INFO[kind][1]:
            template = root / folder / "sys24x64" / "acad.dwt"
            if template.is_file():
                return template.resolve()
    raise ValueError(f"请设置 T30_ROOT 或用 {key} 指定天正{INFO[kind][3]} DWT 模板")


def opening_template(plan, mode):
    """The DWG must be supplied locally. Reject strict requests before drawing."""
    if not plan.get("openings") or mode == "detail":
        return None
    value = os.environ.get("T30_OPENINGS")
    if value:
        path = Path(value).expanduser()
        if path.suffix.lower() == ".dwg" and path.is_file():
            return path.resolve()
    check(mode != "strict", "原生门窗需要 T30_OPENINGS 指向有效的本地门窗 DWG 样板")
    return None


def active_application():
    if sys.platform != "win32":
        raise RuntimeError("实时绘图需 Windows、AutoCAD 2024 和相应天正 T30 软件")
    try:
        import win32com.client as wc
        import pywintypes
    except ImportError as exc:
        raise RuntimeError("请在当前 Python 环境中安装 pywin32") from exc
    try:
        return wc.GetActiveObject("AutoCAD.Application.24.3")
    except pywintypes.com_error as exc:
        raise RuntimeError(
            "找不到运行中的 AutoCAD 2024，请先启动对应的天正专业并打开一张图纸"
        ) from exc


def arr(p):
    import pythoncom
    import win32com.client as wc

    return wc.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, tuple(map(float, p)))


def typed(obj):
    import pythoncom
    import pywintypes
    from win32com.client import dynamic

    return dynamic.Dispatch(
        obj._oleobj_.QueryInterface(pywintypes.IID(IIDS[obj.ObjectName]), pythoncom.IID_IDispatch)
    )


def xy(p):
    return ",".join(f"{n:.6f}".rstrip("0").rstrip(".") for n in p)


def near(x, y, eps=0.01):
    return abs(float(x) - float(y)) <= eps


def bounds(o):
    return [[round(v, 5) for v in p] for p in o.GetBoundingBox()]


def matches(a, b):
    return all(near(x, y) for u, v in zip(a, b) for x, y in zip(u, v))


def read(d, k):
    return d.GetVariable(k)


def idle(a):
    import pywintypes

    until = time.monotonic() + 12
    while time.monotonic() < until:
        try:
            d = a.ActiveDocument
            if a.GetAcadState().IsQuiescent and not read(d, "CMDNAMES"):
                return d
        except pywintypes.com_error:
            pass
        time.sleep(0.14)
    raise TimeoutError("CAD 未空闲。请检查界面中的命令或对话框，不要重复执行。")


def status(a):
    d = idle(a)
    profile = read(d, "CPROFILE")
    arx = {Path(x).name.lower() for x in a.ListArx()}
    core = {
        "tch_kernal.arx",
        "tch_kerncmd.arx",
        "tch_common.arx",
        "tch_utility.arx",
        "tch_initstart.arx",
    }
    kind = next(
        (
            k
            for k, (p, _, module, _) in INFO.items()
            if p == profile and module in arx and core <= arx
        ),
        None,
    )
    return dict(
        ok=True,
        version=a.Version,
        profile=profile,
        mode=kind,
        document=d.Name,
        missing=sorted(core - arx),
        ready=bool(kind and a.Version.startswith("24.3")),
    )


def preview(kind, spec):
    check(kind in INFO, "专业须为 architecture 或 structure")
    p = (prepare_arch if kind == "architecture" else prepare)(spec)
    counts = {k: len(v) for k, v in p.items() if k != "warnings" and isinstance(v, list)}
    if kind == "architecture":
        for i, w in enumerate(p["walls"]):
            check(
                w["thickness"] <= w["length"] and w["height"] > w["thickness"],
                f"walls[{i}] 请检查墙长、墙厚和墙高",
            )
    return dict(ok=True, mode=kind, units="mm", counts=counts, plan=p)


class Job:
    def __init__(self):
        self.path = None
        self.saved = None
        self.stage = "预检"
        self.natives = []
        self.notes = []
        self.scratch = {}
        self.owned_folder = None

    def remember_stage(self, path):
        """Only DWGs created in this job are eligible for cleanup."""
        if (
            path.parent != self.owned_folder
            or path.is_symlink()
            or path.name
            not in {
                name + "_" + self.folder.name[-7:] + ".dwg"
                for name in ("起始", "墙体", "柱网", "梁柱")
            }
        ):
            return
        try:
            self.scratch[path] = self.fingerprint(path)
        except OSError:
            pass

    @staticmethod
    def fingerprint(path):
        info = path.stat(follow_symlinks=False)
        digest = hashlib.sha256()
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                digest.update(chunk)
        return (info.st_ino, info.st_mtime_ns, info.st_size, digest.digest())

    def clean_stages(self, result):
        if not (
            result.get("ok")
            and str(self.path) == result.get("file") == result.get("reopened")
            and self.path.is_file()
            and (self.folder / "核验.json").is_file()
            and self.folder == self.owned_folder
            and self.folder.resolve() == self.folder
            and self.folder.parent == output_root()
        ):
            return
        for path, stamp in self.scratch.items():
            try:
                if (
                    path != self.path
                    and path.parent == self.folder
                    and not path.is_symlink()
                    and not any(path.with_suffix(ext).exists() for ext in (".dwl", ".dwl2"))
                    and self.fingerprint(path) == stamp
                ):
                    path.unlink()
            except OSError:
                continue

    def guard(self):
        d = idle(self.a)
        check(
            Path(d.FullName) == self.path and read(d, "CPROFILE") == INFO[self.kind][0],
            "当前文件或专业已切换，停止操作",
        )
        return d

    def save(self, name):
        d = self.guard()
        previous = self.path
        path = self.folder / (Path(name).stem + "_" + self.folder.name[-7:] + ".dwg")
        check(not path.exists(), "输出文件已存在")
        d.SaveAs(str(path))
        self.path = path
        time.sleep(0.8)
        self.guard()
        self.saved = str(path)
        self.remember_stage(previous)

    def start(self, kind, spec, mode):
        self.kind, self.mode = kind, mode
        check(mode in ("auto", "strict", "detail"), "无效的绘图模式")
        self.plan = p = preview(kind, spec)["plan"]
        self.openings_path = opening_template(p, mode)
        if p.get("openings") and mode == "auto" and self.openings_path is None:
            self.notes.append("未配置有效 T30_OPENINGS，门窗仅绘制定位示意，墙体未开洞")
        if mode == "strict":
            for b in p.get("beams", []):
                check(any(b["start"][i] == b["end"][i] for i in (0, 1)), "此版本无法生成原生斜梁")
        self.stage = "连接"
        a = self.a = active_application()
        st = status(a)
        check(
            st["ready"] and st["mode"] == kind,
            f"当前 {st['profile']}，请先打开天正{INFO[kind][3]} 2024",
        )
        check(int(read(a.ActiveDocument, "SDI")) == 0, "需多文档模式，以便单独新建图纸")
        self.stage = "新建独立图纸"
        tpl = template_for(kind)
        self.folder = output_root() / (
            "天正"
            + INFO[kind][3]
            + "_"
            + time.strftime("%Y%m%d_%H%M%S")
            + "_"
            + uuid.uuid4().hex[:7]
        )
        self.folder.mkdir(parents=True, exist_ok=False)
        self.owned_folder = self.folder
        self.record("输入.json", dict(mode=mode, discipline=kind, spec=spec))
        before = {d.Name for d in a.Documents}
        nd = a.Documents.Add(str(tpl))
        time.sleep(1.5)
        d = idle(a)
        check(
            d.Name == nd.Name
            and d.Name not in before
            and not d.FullName
            and d.ModelSpace.Count == 0
            and read(d, "CPROFILE") == INFO[kind][0],
            "新图身份校验失败",
        )
        d.SetVariable("INSUNITS", 4)
        self.path = self.folder / ("起始_" + self.folder.name[-7:] + ".dwg")
        check(not self.path.exists(), "起始文件已存在")
        d.SaveAs(str(self.path))
        time.sleep(0.9)
        self.guard()
        points = []
        for w in p.get("walls", []) + p.get("beams", []):
            points.extend((w["start"], w["end"]))
        for r in p.get("columns", []) + p.get("slabs", []) + p.get("footings", []):
            points += r["polygon"]
        xs, ys = zip(*points)
        delta = max(1800, 0.15 * max(max(xs) - min(xs), max(ys) - min(ys)))
        a.ZoomWindow(
            arr((min(xs) - delta, min(ys) - delta, 0)), arr((max(xs) + delta, max(ys) + delta, 0))
        )
        extra = self.arch() if kind == "architecture" else self.struct()
        d = self.guard()
        d.Regen(1)
        a.ZoomExtents()
        a.ZoomScaled(0.82, 1)
        self.stage = "保存及重开校验"
        self.verify(d, extra)
        self.save("天正" + INFO[kind][3] + "平面.dwg")
        d = self.guard()
        check(d.Saved, "图纸有未保存变更")
        d.Close(False)
        time.sleep(0.9)
        a.Documents.Open(str(self.path))
        time.sleep(1.3)
        d = self.guard()
        self.verify(d, extra)
        check(self.path.stat().st_size > 1024, "保存失败")
        result = dict(
            ok=True,
            mode=kind,
            file=str(self.path),
            reopened=str(self.path),
            native=dict(collections.Counter(x["type"] for x in self.natives)),
            cad_details=len(extra),
            entities=d.ModelSpace.Count,
            warnings=self.notes,
            report=str(self.folder / "核验.json"),
        )
        self.record("核验.json", dict(**result, objects=self.natives, details=extra))
        self.clean_stages(result)
        return result

    def record(self, name, payload):
        with (self.folder / name).open("x", encoding="utf8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)

    def create(self, cmd, pts, cls):
        d = self.guard()
        n = d.ModelSpace.Count
        line = (
            "\n".join([cmd, *map(xy, pts), ""] + ([""] if cmd in ("TGWall", "TDrawBeam") else []))
            + "\n"
        )
        d.SendCommand(line)
        time.sleep(0.35)
        d = self.guard()
        c = d.ModelSpace.Count
        check(c == n + 1, f"{cmd} 新增 {c - n} 个对象，预期 1 个，停止以免重复")
        obj = d.ModelSpace.Item(n)
        check(obj.ObjectName == cls, f"{cmd} 得到 {obj.ObjectName}，预期 {cls}")
        return obj

    def track(self, e, i, **kw):
        self.natives.append(dict(handle=e.Handle, type=e.ObjectName, layer=e.Layer, index=i, **kw))

    def omit(self, msg, e=None):
        if e is not None:
            d = self.guard()
            n = d.ModelSpace.Count
            e.Delete()
            d.Regen(1)
            check(d.ModelSpace.Count == n - 1, "候选图元清理失败")
        if self.mode == "strict":
            raise ValueError(msg)
        self.notes.append(msg)

    def struct(self):
        import dwg_details

        p = self.plan
        self.notes.extend(p["warnings"])
        cols, beams = set(), set()
        for i, r in enumerate(p["columns"]):
            self.stage = f"柱 {i + 1}"
            e = self.create("TRectColu", [[r["x"], r["y"]]], "TDbColumn")
            o = typed(e)
            if not near(o.ColumnWidthB, r["b"]):
                o.ColumnWidthB = r["b"]
            if not near(o.ColumnHeightH, r["h"]):
                o.ColumnHeightH = r["h"]
            o.Update()
            check(
                matches(bounds(e), [r["polygon"][0], r["polygon"][2]]), f"柱 {i + 1} 截面或中心错误"
            )
            self.track(e, i, b=r["b"], h=r["h"], center=[r["x"], r["y"]])
            cols.add(i)
        if cols:
            self.save("柱网.dwg")
        preset = None
        for i, r in enumerate(p["beams"]):
            self.stage = f"梁 {i + 1}"
            u, v = r["start"], r["end"]
            if (
                self.mode == "detail"
                or (u[0] != v[0] and u[1] != v[1])
                or (preset and not all(near(r[k], n) for k, n in zip("bh", preset)))
            ):
                self.omit(f"梁 {i + 1} 使用裁切至柱面的 CAD 双线及截面标注")
                continue
            e = self.create("TDrawBeam", [u, v], "TDbStruBeam")
            box = bounds(e)
            axis = int(u[0] == v[0])
            k = 1 - axis
            preset = [box[1][k] - box[0][k], box[1][2] - box[0][2]]
            if not (
                all(near(r[key], val) for key, val in zip("bh", preset))
                and near((box[0][k] + box[1][k]) / 2, u[k])
                and all(near(pt[axis], n) for pt, n in zip(box, sorted([u[axis], v[axis]])))
            ):
                self.omit(
                    f"梁 {i + 1} 天正当前截面 {preset} 或位置不符，使用 CAD 双线及截面标注", e
                )
                continue
            self.track(e, i, b=r["b"], h=r["h"], bbox=box)
            beams.add(i)
        if beams:
            self.save("梁柱.dwg")
        self.stage = "基础、板和标注"
        return dwg_details.render(self.guard(), p, cols, beams)

    def opening_samples(self):
        """Explode a user-supplied template outside the allowed plan extents."""
        path = self.openings_path
        d = self.guard()
        block = d.ModelSpace.InsertBlock(arr((0, -20000000, 0)), str(path), 1.0, 1.0, 1.0, 0.0)
        refs = block.Explode()
        block.Delete()
        library = {}
        stock = []
        for item in refs:
            e = d.HandleToObject(item.Handle)
            stock.append(e)
            if e.ObjectName == "TDbOpening":
                span = bounds(e)
                library[str(typed(e).GetKind)] = (
                    e,
                    arr(((span[0][0] + span[1][0]) / 2, -20000000, 0)),
                )
        check(
            set(library) == {"门", "窗"}
            and len(stock) == 3
            and sum(e.ObjectName == "TDbWall" for e in stock) == 1,
            "样板模型空间须只有一面天正墙体、一扇普通门及一扇普通窗",
        )
        wall = next(e for e in stock if e.ObjectName == "TDbWall")
        low, high = bounds(wall)
        check(
            near((low[1] + high[1]) / 2, -20000000)
            and high[0] - low[0] > high[1] - low[1]
            and near(low[2], 0)
            and near(high[1] - low[1], typed(wall).LeftWidth + typed(wall).RightWidth),
            "样板须以毫米为单位，基点为原点，居中水平墙沿 X 轴绘制",
        )
        return library, stock

    def arch(self):
        import arch_details

        p = self.plan
        walls = []
        for i, w in enumerate(p["walls"]):
            self.stage = f"墙 {i + 1}"
            e = self.create("TGWall", [w["start"], w["end"]], "TDbWall")
            o = typed(e)
            half = w["thickness"] / 2
            if not near(o.LeftWidth, half):
                o.LeftWidth = half
            if not near(o.RightWidth, half):
                o.RightWidth = half
            if not near(o.Height, w["height"]):
                o.Height = w["height"]
            o.Update()
            self.track(e, i, thickness=w["thickness"], height=w["height"], holes=0.0)
            walls.append(self.natives[-1])
        self.save("墙体.dwg")
        guides = set()
        lib, stock = {}, []
        if p["openings"] and self.openings_path:
            self.stage = "加载原生门窗样板"
            lib, stock = self.opening_samples()
        for i, r in enumerate(p["openings"]):
            self.stage = f"门窗 {i + 1}"
            expected = "门" if r["kind"] == "door" else "窗"
            if not self.openings_path:
                self.omit(f"门窗 {i + 1} 为定位示意，未开洞")
                guides.add(i)
                continue
            d = self.guard()
            sample, base = lib[expected]
            e = d.HandleToObject(sample.Copy().Handle)
            w = p["walls"][r["wall"]]
            angle = math.atan2(w["end"][1] - w["start"][1], w["end"][0] - w["start"][0])
            if angle:
                e.Rotate(base, angle)
            e.Move(base, arr((*r["point"], 0)))
            o = typed(e)
            preset = str(o.GetKind)
            if preset != expected:
                self.omit(f"门窗 {i + 1} 当前预设为{preset}，改画定位示意，未开洞", e)
                guides.add(i)
                continue
            if not near(o.Width, r["width"]):
                o.Width = r["width"]
            if not near(o.Height, r["height"]):
                o.Height = r["height"]
            if not near(o.WinSill, r["sill"]):
                o.WinSill = r["sill"]
            o.Update()
            self.guard().Regen(1)
            self.track(
                e,
                i,
                kind=preset,
                width=r["width"],
                height=r["height"],
                sill=r["sill"],
                wall=r["wall"],
                point=r["point"],
            )
            walls[r["wall"]]["holes"] += r["width"] * r["height"] / 1e6
        if stock:
            self.guard()
            for e in sorted(stock, key=lambda t: t.ObjectName == "TDbWall"):
                e.Delete()
            self.guard().Regen(1)
        self.stage = "定位和注记"
        return arch_details.render(self.guard(), p, guides)

    def verify(self, d, extra):
        check(int(read(d, "INSUNITS")) == 4, "单位非毫米")
        rows = self.natives + extra
        check(
            len({r["handle"] for r in rows}) == len(rows) == d.ModelSpace.Count,
            f"清单和实际图元数不符 {len(rows)} / {d.ModelSpace.Count}",
        )
        for r in rows:
            e = d.HandleToObject(r["handle"])
            cls = e.ObjectName
            check(cls == r["type"] and e.Layer == r["layer"], f"类型或图层不符 {r['handle']}")
            if cls == "AcDbText":
                check(e.TextString == r.get("text", e.TextString), "标注内容不符")
                r.update(text=e.TextString)
            if cls == "AcDbPolyline" and "polygon" in r:
                check(
                    bool(e.Closed)
                    and all(near(x, y) for x, y in zip(e.Coordinates, sum(r["polygon"], []))),
                    "板或基础轮廓不符",
                )
            if cls == "AcDbLine" and "start" in r and "end" in r:
                check(matches([e.StartPoint, e.EndPoint], [r["start"], r["end"]]), "线段端点不符")
            if r.get("role") == "dimension":
                check(near(e.Measurement, math.dist(r["start"], r["end"])), "尺寸标注读数不符")
            if cls == "TDbColumn":
                b, h = r["b"] / 2, r["h"] / 2
                x, y = r["center"]
                check(matches(bounds(e), [[x - b, y - h], [x + b, y + h]]), "柱截面或位置不符")
            elif cls == "TDbStruBeam":
                check(matches(bounds(e), r["bbox"]), "梁几何已变化")
            elif cls == "TDbWall":
                o = typed(e)
                w = self.plan["walls"][r["index"]]
                span = bounds(e)
                axis = int(w["start"][0] == w["end"][0])
                k = 1 - axis
                ext = sorted([w["start"][axis], w["end"][axis]])
                tol = max(x["thickness"] for x in self.plan["walls"]) / 2 + 0.01
                check(
                    near(o.LeftWidth, r["thickness"] / 2)
                    and near(o.RightWidth, r["thickness"] / 2)
                    and near(o.Height, r["height"])
                    and near((span[0][k] + span[1][k]) / 2, w["start"][k])
                    and all(near(pt[axis], x, tol) for pt, x in zip(span, ext)),
                    f"墙体几何不符 {span}",
                )
                area = float(o.HoleArea or 0)
                check(near(area, r["holes"], 0.0051), f"门窗开洞面积不符 {area} / {r['holes']}")
                r.update(bbox=span, measured_area_m2=area)
            elif cls == "TDbOpening":
                o = typed(e)
                check(
                    str(o.GetKind) == r["kind"]
                    and near(o.Width, r["width"])
                    and near(o.Height, r["height"])
                    and near(o.WinSill, r["sill"]),
                    "门窗类别或尺寸不符",
                )
                w = self.plan["walls"][r["wall"]]
                k = int(w["start"][0] == w["end"][0])
                box = bounds(e)
                check(
                    near((box[0][k] + box[1][k]) / 2, r["point"][k], max(2, 0.02 * r["width"])),
                    f"门窗中心不符 {box}",
                )
                r["bbox"] = box


def worker(data):
    j = Job()
    try:
        if data["kind"] == "status":
            j.stage = "连接"
            return status(active_application())
        return j.start(data["kind"], data["spec"], data.get("mode", "auto"))
    except Exception as e:
        result = dict(ok=False, stage=j.stage, error=str(e)[:420], checkpoint=j.saved)
        if j.owned_folder is not None and j.owned_folder.resolve() == j.owned_folder:
            try:
                j.record("未通过.json", result)
            except OSError:
                pass
        return result


if __name__ == "__main__":
    try:
        result = worker(json.loads(sys.stdin.buffer.read().decode("utf-8-sig")))
    except (UnicodeError, json.JSONDecodeError) as exc:
        result = dict(ok=False, stage="输入", error=str(exc)[:200])
    print(json.dumps(result, ensure_ascii=True))
