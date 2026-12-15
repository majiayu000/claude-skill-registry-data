"""Validate 2D architectural plans in mm. No CAD connection or file access."""

_LIMIT = 10_000_000
_EPS = 1e-7  # Below the 0.001 mm input grid, including half-widths.


def _fields(obj, required, path, optional=()):
    if (
        not isinstance(obj, dict)
        or set(required) - obj.keys()
        or obj.keys() - set(required) - set(optional)
    ):
        raise ValueError(
            f"{path} 字段不符，必填 {', '.join(required)}"
            + (f"，可选 {', '.join(optional)}" if optional else "")
        )


def _mm(value, path, minimum=1):
    if type(value) not in (float, int) or not minimum <= value <= _LIMIT:
        raise ValueError(f"{path} 须为 {minimum} 至 {_LIMIT} mm 的有限数")
    return round(float(value), 3)


def _point(value, path):
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise ValueError(f"{path} 须为二维坐标 [x, y]")
    return [_mm(v, path, -_LIMIT) for v in value]


def _box(a, b, axis, thickness):
    """Wall footprint, or opening footprint between its two jambs."""
    spans = [tuple(sorted((a[i], b[i]))) for i in (0, 1)]
    c = a[1 - axis]
    spans[1 - axis] = (c - thickness / 2, c + thickness / 2)
    return spans


def _overlap(box, other):
    return all(min(b, d) - max(a, c) > _EPS for (a, b), (c, d) in zip(box, other))


def prepare_arch(spec):
    """Return a fresh plan. Offsets follow the directed host axis to the opening centre."""
    _fields(spec, ("walls",), "spec", ("openings", "notes", "dimensions"))
    spec = spec.copy()
    dimensions = spec.pop("dimensions", False)
    if type(dimensions) is not bool:
        raise ValueError("dimensions 须为布尔值")
    if (
        not all(isinstance(v, list) for v in spec.values())
        or not spec["walls"]
        or sum(map(len, spec.values())) > 1000
    ):
        raise ValueError("各组须为列表，至少一面墙，所有项目合计最多 1000 个")

    walls, openings, notes = [], [], []
    axes, boxes, cuts = [], [], []
    for i, raw in enumerate(spec["walls"]):
        path = f"walls[{i}]"
        _fields(raw, ("start", "end", "thickness", "height"), path)
        a = _point(raw["start"], path + ".start")
        b = _point(raw["end"], path + ".end")
        t = _mm(raw["thickness"], path + ".thickness")
        h = _mm(raw["height"], path + ".height")
        axis = 0 if a[1] == b[1] else 1
        length = round(abs(b[axis] - a[axis]), 3)
        if a[1 - axis] != b[1 - axis] or length < 1:
            raise ValueError(f"{path} 须为长度至少 1 mm 的水平墙或竖直墙")
        box = _box(a, b, axis, t)
        if any(abs(v) > _LIMIT + _EPS for v in box[1 - axis]):
            raise ValueError(f"{path} 墙边超出坐标范围")
        for j, other in enumerate(boxes):
            if axes[j] == axis and _overlap(box, other):
                raise ValueError(f"{path} 与 walls[{j}] 平行重叠")
        walls.append(dict(start=a, end=b, thickness=t, height=h, length=length))
        axes.append(axis)
        boxes.append(box)

    for i, raw in enumerate(spec.get("openings", [])):
        path = f"openings[{i}]"
        _fields(raw, ("wall", "offset", "kind", "width", "height"), path, ("sill",))
        idx, kind = raw["wall"], raw["kind"]
        if type(idx) is not int or not 0 <= idx < len(walls):
            raise ValueError(f"{path}.wall 须为从 0 开始的有效墙索引")
        if kind not in ("door", "window") or (kind == "window" and "sill" not in raw):
            raise ValueError(f"{path}.kind 仅接受 door 或 window，窗须给出 sill")
        sill = _mm(raw.get("sill", 0), path + ".sill", 0)
        if kind == "door" and raw.get("sill", 0) != 0:
            raise ValueError(f"{path} 门的 sill 必须为 0")
        w = _mm(raw["width"], path + ".width")
        h = _mm(raw["height"], path + ".height")
        offset = _mm(raw["offset"], path + ".offset")
        host, axis = walls[idx], axes[idx]
        if (
            offset < w / 2 - _EPS
            or offset + w / 2 > host["length"] + _EPS
            or sill + h > host["height"] + _EPS
        ):
            raise ValueError(f"{path} 超出宿主墙的长度或高度")
        point = host["start"].copy()
        direction = 1 if host["end"][axis] > point[axis] else -1
        point[axis] = round(point[axis] + direction * offset, 3)
        a, b = point.copy(), point.copy()
        a[axis] -= w / 2
        b[axis] += w / 2
        cut = _box(a, b, axis, host["thickness"])
        for j, other in enumerate(boxes):
            if j != idx and _overlap(cut, other):
                raise ValueError(f"{path} 跨越与 walls[{j}] 的交接处")
        for j, other in enumerate(cuts):
            if _overlap(cut, other):
                raise ValueError(f"{path} 与 openings[{j}] 重叠")
        cuts.append(cut)
        openings.append(
            dict(wall=idx, offset=offset, kind=kind, width=w, height=h, sill=sill, point=point)
        )

    for i, raw in enumerate(spec.get("notes", [])):
        path = f"notes[{i}]"
        _fields(raw, ("point", "text", "height"), path)
        text = raw["text"]
        if (
            not isinstance(text, str)
            or not 1 <= len(text) <= 80
            or text != text.strip()
            or not any(c.isalnum() for c in text)
            or any(not (c.isalnum() or c in " _-.()（）[]【】×:：、，。±+㎡") for c in text)
        ):
            raise ValueError(f"{path}.text 须为 80 字以内的普通单行文字")
        notes.append(
            dict(
                point=_point(raw["point"], path + ".point"),
                text=text,
                height=_mm(raw["height"], path + ".height"),
            )
        )
    return dict(walls=walls, openings=openings, notes=notes, dimensions=dimensions)
