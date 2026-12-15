"""Editable structural plan details for a new millimetre model-space drawing.

No active application lookup, commands, file I/O, or system variable changes.
The caller owns the document, native entities, saving and post-save checks.
"""

from math import cos, pi, sin


_KINDS = {
    "columns": ("柱", "Z", 1, 35),
    "beams": ("梁", "L", 4, 25),
    "footings": ("基础", "J", 3, 25),
    "slabs": ("板", "B", 8, 18),
}
_STYLE = "T30P-GB"


def _array(values):
    import pythoncom
    from win32com.client import VARIANT

    return VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, tuple(map(float, values)))


def _point(pt):
    return _array((*pt, 0.0))


def _bounds(points):
    xs, ys = zip(*points)
    return min(xs), min(ys), max(xs), max(ys)


def _intersect(a, b):
    return not (a[0] >= b[2] or a[2] <= b[0] or a[1] >= b[3] or a[3] <= b[1])


def _label(kind, index, item):
    tag = item["tag"] or f"{_KINDS[kind][1]}{index + 1}"

    def mm(v):
        return f"{v:.6f}".rstrip("0").rstrip(".")

    text = f"{tag}  {mm(item['b'])}×{mm(item['h'])}"
    return text + (f"  厚{mm(item['t'])}" if kind == "slabs" else "")


def _candidates(kind, item, w, h):
    """Return anchor, centre and readable orientation, nearest choices first."""
    if kind == "beams":
        angle = item["angle"]
        a, b = item["clipped_start"], item["clipped_end"]
        x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        for s in (1, -1, 3, -3):
            off = (item["b"] / 2 + abs(s) * h) * (1 if s > 0 else -1)
            yield (x, y), (x - sin(angle) * off, y + cos(angle) * off), angle
        return
    x, y = item["x"], item["y"]
    a, b = item["b"] / 2, item["h"] / 2
    if kind == "slabs":
        for ox, oy in ((0, 0), (0, 0.4), (0, -0.4), (0.4, 0), (-0.4, 0)):
            yield (x, y), (x + a * ox, y + b * oy), 0.0
    if kind == "columns":
        for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
            yield (x + dx * a, y + dy * b), (x + dx * (a + w / 2 + h), y + dy * (b + 1.4 * h)), 0.0
    for dx, dy in ((0, -1), (0, 1), (1, 0), (-1, 0)):
        yield (x + dx * a, y + dy * b), (x + dx * (a + w / 2 + h), y + dy * (b + 1.3 * h)), 0.0


def _layout(plan):
    blocked, span, axes = [], [], []
    for kind in _KINDS:
        for item in plan[kind]:
            if kind == "beams":
                edges = item["edges"]
                axes.extend((item["start"], item["end"]))
                # Split long diagonals into short boxes instead of blocking their entire AABB.
                for p, q in edges:
                    span.extend((p, q))
                    parts = 12 if p[0] != q[0] and p[1] != q[1] else 1
                    last = p
                    for k in range(1, parts + 1):
                        end = [p[i] + (q[i] - p[i]) * k / parts for i in (0, 1)]
                        blocked.append(_bounds([last, end]))
                        last = end
            else:
                poly = item["polygon"]
                span.extend(poly)
                if kind == "columns":
                    blocked.append(_bounds(poly))
                    axes.append((item["x"], item["y"]))
                else:
                    blocked.extend(_bounds(pair) for pair in zip(poly, poly[1:] + poly[:1]))
    left, bottom, right, top = _bounds(span)
    h = min(200.0, max(120.0, max(right - left, top - bottom) / 45))
    labels = []
    floor = bottom
    margin = right
    # Beam elevations and slab notes benefit most from a position inside the bay.
    for kind in ("beams", "slabs", "columns", "footings"):
        for i, item in enumerate(plan[kind]):
            text = _label(kind, i, item)
            width = h * sum(0.82 if ch.isascii() else 1.15 for ch in text)
            for anchor, pos, angle in _candidates(kind, item, width, h):
                c, s = abs(cos(angle)), abs(sin(angle))
                rx, ry = (width * c + h * s) / 2 + 0.3 * h, (width * s + h * c) / 2 + 0.3 * h
                rect = (pos[0] - rx, pos[1] - ry, pos[0] + rx, pos[1] + ry)
                if not any(_intersect(rect, box) for box in blocked):
                    break
            else:
                # No collision-free local position. Leave space for a leader.
                angle = 0.0
                pos = (margin + 2 * h + width / 2, anchor[1])
                rect = (
                    pos[0] - width / 2 - h / 2,
                    pos[1] - h,
                    pos[0] + width / 2 + h / 2,
                    pos[1] + h,
                )
            blocked.append(rect)
            margin, floor = max(margin, rect[2]), min(floor, rect[1])
            leader = None
            if kind == "columns" or rect[0] > right + h:
                nearest = (
                    max(rect[0], min(rect[2], anchor[0])),
                    max(rect[1], min(rect[3], anchor[1])),
                )
                if anchor != nearest:
                    leader = [list(anchor), list(nearest)]
            labels.append((kind, i, text, list(pos), angle, leader))
    dims = []
    if axes:
        x0, y0, x1, y1 = _bounds(axes)
        if x1 - x0 > 0.001:
            dims.append(([x0, y0], [x1, y0], [(x0 + x1) / 2, floor - 3 * h]))
        if y1 - y0 > 0.001:
            dims.append(([x1, y0], [x1, y1], [margin + 3 * h, (y0 + y1) / 2]))
    return h, labels, dims


def render(d, plan, native_columns, native_beams):
    """Supplement prepare() output; native sets contain zero-based item indices."""
    skip = {"columns": set(native_columns), "beams": set(native_beams)}
    for kind, indices in skip.items():
        if any(type(n) is not int or not 0 <= n < len(plan[kind]) for n in indices):
            raise ValueError(f"Invalid native indices for {kind}")
    height, labels, dims = _layout(plan)
    model = d.ModelSpace
    created, layers = [], set()

    def layer(name, color, weight):
        if name not in layers:
            try:
                d.Layers.Item(name)
            except Exception:
                entry = d.Layers.Add(name)
                entry.color = color
                entry.Lineweight = weight
            layers.add(name)
        return name

    try:
        d.TextStyles.Item(_STYLE)
    except Exception:
        style = d.TextStyles.Add(_STYLE)
        style.fontFile = "gbenor.shx"
        style.BigFontFile = "gbcbig.shx"

    def record(entity, name, kind, index, role, **geometry):
        entity.Layer = name
        created.append(
            dict(
                handle=str(entity.Handle),
                type=str(entity.ObjectName),
                layer=name,
                kind=kind,
                index=index,
                role=role,
                **geometry,
            )
        )

    for kind in ("slabs", "footings", "beams", "columns"):
        title, _, color, weight = _KINDS[kind]
        for i, item in enumerate(plan[kind]):
            if i in skip.get(kind, ()):
                continue
            name = layer(f"T30P-{title}-轮廓", color, weight)
            if kind == "beams":
                for a, b in item["edges"]:
                    entity = model.AddLine(_point(a), _point(b))
                    record(entity, name, kind, i, "edge", start=a, end=b)
            else:
                poly = item["polygon"]
                entity = model.AddLightWeightPolyline(_array(v for pt in poly for v in pt))
                entity.Closed = True
                record(entity, name, kind, i, "outline", polygon=poly)

    for kind, i, text, centre, angle, leader in labels:
        if leader:
            name = layer("T30P-引线", 8, 13)
            e = model.AddLine(*map(_point, leader))
            record(e, name, kind, i, "leader", start=leader[0], end=leader[1])
        name = layer(f"T30P-{_KINDS[kind][0]}-标注", 7, 18)
        entity = model.AddText(text, _point(centre), height)
        entity.StyleName = _STYLE
        entity.Alignment = 10  # acAlignmentMiddleCenter
        entity.TextAlignmentPoint = _point(centre)
        entity.Rotation = angle % (2 * pi)
        record(entity, name, kind, i, "label", text=text, center=centre, angle=angle, height=height)

    for i, (a, b, pos) in enumerate(dims):
        name = layer("T30P-总尺寸", 2, 18)
        dim = model.AddDimAligned(_point(a), _point(b), _point(pos))
        dim.ScaleFactor = 1.0
        dim.LinearScaleFactor = 1.0
        dim.TextStyle = _STYLE
        dim.TextHeight = height
        dim.ArrowheadSize = height * 0.72
        dim.TextGap = height * 0.25
        dim.ExtensionLineExtend = height * 0.45
        dim.ExtensionLineOffset = height * 0.5
        length = max(abs(b[k] - a[k]) for k in (0, 1))
        dim.PrimaryUnitsPrecision = 0 if abs(length - round(length)) < 1e-6 else 3
        record(dim, name, "overall", i, "dimension", start=a, end=b, position=pos)
    return created
