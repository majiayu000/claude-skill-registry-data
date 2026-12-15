"""Offline plan validation and optional live Tianzheng drafting. Python 3.11+."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import threading

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE))

from t30_engine import preview  # noqa: E402 - support Python's isolated mode

FIELDS = {
    "architecture": {"walls", "openings", "notes", "dimensions"},
    "structure": {"columns", "beams", "footings", "slabs"},
}
APPS = {"architecture": "天正建筑", "structure": "天正结构"}
LOCK = threading.Lock()


def examples():
    return {
        kind: json.loads((HERE.parent / "examples" / f"{kind}.json").read_text(encoding="utf-8"))
        for kind in FIELDS
    }


def propose(spec, discipline="auto", mode="auto"):
    """Route by the requested output geometry, never by the currently open file."""
    if not isinstance(spec, dict) or not spec:
        raise ValueError("请给出墙或梁柱板基础等构件参数")
    if discipline not in ("auto", *FIELDS) or mode not in ("auto", "strict", "detail"):
        raise ValueError("请检查 discipline 和 mode")
    extra = spec.keys() - set.union(*FIELDS.values())
    if extra:
        raise ValueError("未知参数 " + ", ".join(sorted(extra)))
    kinds = [k for k, fields in FIELDS.items() if spec.keys() & fields]
    if discipline != "auto" and kinds != [discipline]:
        raise ValueError("专业与输入构件不一致，请核对输入")
    proposals = []
    for kind in kinds:
        part = {k: v for k, v in spec.items() if k in FIELDS[kind]}
        item = preview(kind, part)
        plan = item["plan"]
        hints = list(plan.get("warnings", []))
        if kind == "structure":
            if plan["slabs"] or plan["footings"]:
                hints.append("板与基础采用可编辑 CAD 轮廓，strict 也只约束梁柱。")
            if plan["beams"]:
                diagonal = any(
                    all(b["start"][i] != b["end"][i] for i in (0, 1)) for b in plan["beams"]
                )
                if diagonal and mode == "strict":
                    raise ValueError("斜梁只支持 CAD 双线，无法满足原生梁要求")
                hints.append(
                    {
                        "auto": "斜梁或预设不匹配的梁使用 CAD 双线并标注截面。",
                        "strict": "需要当前天正梁预设与输入一致。",
                        "detail": "梁将采用 CAD 双线。",
                    }[mode]
                )
        elif plan["openings"]:
            hints.append(
                {
                    "auto": "需要本地 T30_OPENINGS 样板，缺少时只画定位示意。",
                    "strict": "需要本地 T30_OPENINGS 样板才能开洞。",
                    "detail": "门窗仅定位，不开洞。",
                }[mode]
            )
        item.update(
            tool="t30_draw_" + kind,
            application=APPS[kind],
            mode_argument=mode,
            spec_fields=list(part),
            warnings=hints,
        )
        proposals.append(item)
    if len(proposals) == 1:
        return proposals[0]
    return dict(
        ok=True,
        mode="mixed",
        separate_drawings=True,
        proposals=proposals,
        note="按 spec_fields 拆分原始输入，分别使用对应天正专业。",
    )


def run_worker(kind, spec=None, mode="auto"):
    """Bound the lifetime of the COM client. Never terminate or start AutoCAD."""
    if sys.platform != "win32":
        return dict(ok=False, error="实时操作需要 Windows 和已启动的天正 T30 / AutoCAD 2024")
    if not LOCK.acquire(blocking=False):
        return dict(ok=False, error="该服务正在处理另一项 CAD 请求")
    try:
        request = json.dumps(dict(kind=kind, spec=spec, mode=mode), allow_nan=False)
        worker = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(HERE / "t30_engine.py")],
            cwd=HERE,
            input=request,
            capture_output=True,
            encoding="utf-8",
            env={k: v for k, v in os.environ.items() if k.upper() != "PYTHONPATH"},
            timeout=25 if kind == "status" else 285,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        if worker.returncode:
            return dict(ok=False, error="本地绘图进程异常退出，请先查看 CAD 和阶段图。")
        return json.loads(worker.stdout)
    except subprocess.TimeoutExpired:
        return dict(ok=False, error="等待超时，已保留 CAD。请检查命令行和阶段图后再决定是否重试。")
    finally:
        LOCK.release()


def execute(action, spec=None, discipline="auto", mode="auto"):
    if action == "schema":
        return examples()
    if action == "status":
        state = run_worker("status")
        state["available_draw_tool"] = "t30_draw_" + state["mode"] if state.get("ready") else None
        return state
    plan = propose(spec, discipline, mode)
    if action == "preview":
        return plan
    if action != "draw" or plan["mode"] not in FIELDS:
        raise ValueError("一次绘图只接受一个专业，请拆分原始参数")
    return run_worker(plan["mode"], spec, mode)


def read_plan(path):
    obj = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(obj, dict):
        raise ValueError("需要 JSON 对象")
    if "spec" not in obj:
        return {"spec": obj}
    if obj.keys() - {"spec", "mode", "discipline"}:
        raise ValueError("外层只接受 spec、mode、discipline")
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["schema", "preview", "status", "draw"])
    parser.add_argument("plan", nargs="?", type=Path)
    args = parser.parse_args()
    if (args.action in ("preview", "draw")) != bool(args.plan):
        parser.error("只有 preview 和 draw 需要一个 UTF-8 JSON 参数文件")
    try:
        result = execute(args.action, **(read_plan(args.plan) if args.plan else {}))
    except (ValueError, OSError, TypeError, OverflowError) as exc:
        result = dict(ok=False, error=str(exc)[:400])
    sys.stdout.buffer.write(
        (json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")
    )
    return 0 if result.get("ok", True) else 1


if __name__ == "__main__":
    sys.exit(main())
