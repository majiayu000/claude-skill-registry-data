"""Editable opening guides and annotations. These never cut or modify the host wall."""

from unicodedata import east_asian_width


def _point(xy):
    import pythoncom
    from win32com.client import VARIANT

    return VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, (float(xy[0]), float(xy[1]), 0.0))


def _fmt(mm):
    return f"{mm:.3f}".rstrip("0").rstrip(".") if mm else "0"


def _width(s, h):
    return h * sum(1.45 if east_asian_width(c) in ("W", "F") else 0.93 for c in s)


def render(d, plan, guides):
    """Draw only unhosted opening guides, plus all notes. Return a creation ledger."""
    indices = set(guides)
    if any(type(i) is not int or not 0 <= i < len(plan["openings"]) for i in indices):
        raise ValueError("门窗示意索引超出范围")
    dimensions = plan.get("dimensions", False)
    if not indices and not plan["notes"] and not dimensions:
        return []
    layers = {}
    if dimensions:
        layers["T30-A-DIM"] = 2
    if indices:
        layers.update({"T30-A-GUIDE": 4, "T30-A-GUIDE-TEXT": 2, "T30-A-GUIDE-LIST": 7})
    if plan["notes"]:
        layers["T30-A-NOTE"] = 7
    existing = {layer.Name.upper(): layer for layer in d.Layers}
    for name, colour in layers.items():
        if name not in existing:
            d.Layers.Add(name).color = colour
        elif existing[name].Lock or existing[name].Freeze or not existing[name].LayerOn:
            raise ValueError(f"示意图层不可编辑或不可见 {name}")

    style = "T30-A-CN"
    if style not in {s.Name.upper() for s in d.TextStyles}:
        font = d.TextStyles.Add(style)
        font.fontFile = "gbenor.shx"
        font.BigFontFile = "gbcbig.shx"
    model, ledger = d.ModelSpace, []

    def track(entity, layer):
        entity.Layer = layer
        ledger.append(
            dict(handle=str(entity.Handle), layer=str(entity.Layer), type=str(entity.ObjectName))
        )

    def line(a, b, layer="T30-A-GUIDE"):
        track(model.AddLine(_point(a), _point(b)), layer)

    def text(p, s, h, layer="T30-A-GUIDE-TEXT"):
        position = _point(p)
        e = model.AddText(s, position, float(h))
        e.StyleName = style
        e.Height = float(h)
        e.Alignment = 10  # acAlignmentMiddleCenter
        e.TextAlignmentPoint = position
        track(e, layer)
        ledger[-1].update(text=s)

    # Axis-aligned bounds for positioning the guide labels and side schedule.
    blocked = []
    for w in plan["walls"]:
        a, b = w["start"], w["end"]
        r = w["thickness"] / 2
        blocked.append(
            (min(a[0], b[0]) - r, min(a[1], b[1]) - r, max(a[0], b[0]) + r, max(a[1], b[1]) + r)
        )
    xs, ys = [v[0] for v in blocked], [v[1] for v in blocked]
    left, bottom = min(xs), min(ys)
    right, top = max(v[2] for v in blocked), max(v[3] for v in blocked)
    h = max(80.0, min(165.0, max(right - left, top - bottom) / 52))
    if dimensions:
        points = [w[key] for w in plan["walls"] for key in ("start", "end")]
        for axis in (0, 1):
            transverse = 1 - axis
            coords = [pt[axis] for pt in points]
            lo, hi = min(coords), max(coords)
            if hi - lo < 1:
                continue
            for side in (-1, 1):
                boundary = (min if side < 0 else max)(pt[transverse] for pt in points)
                face = (left, bottom)[transverse] if side < 0 else (right, top)[transverse]

                def at(u, v=boundary):
                    return [u, v] if axis == 0 else [v, u]

                marks = {lo, hi}
                if not indices:
                    for op in plan["openings"]:
                        w = plan["walls"][op["wall"]]
                        if w["start"][transverse] == w["end"][transverse] == boundary:
                            mid = op["point"][axis]
                            marks.update((mid - op["width"] / 2, mid + op["width"] / 2))
                marks = sorted(marks)
                chain = len(marks) > 2 and min(b - a for a, b in zip(marks, marks[1:])) > 5 * h
                if not chain and side > 0:
                    continue
                spacing = 8 * h if indices else 4 * h
                spans = [(a, b, spacing) for a, b in zip(marks, marks[1:])] if chain else []
                if side < 0:
                    spans.append((lo, hi, spacing + (3.6 * h if chain else 0)))
                for a, b, off in spans:
                    p, q = at(a), at(b)
                    pos = at((a + b) / 2, face + side * off)
                    dim = model.AddDimAligned(_point(p), _point(q), _point(pos))
                    dim.ScaleFactor = 1.0
                    dim.LinearScaleFactor = 1.0
                    dim.TextStyle = style
                    dim.TextHeight = h
                    dim.ArrowheadSize = 0.65 * h
                    dim.TextGap = 0.25 * h
                    dim.ExtensionLineOffset = 0.45 * h
                    dim.ExtensionLineExtend = 0.4 * h
                    dim.PrimaryUnitsPrecision = 0 if abs(b - a - round(b - a)) < 1e-6 else 3
                    track(dim, "T30-A-DIM")
                    ledger[-1].update(role="dimension", start=p, end=q, position=pos)
    for n in plan["notes"]:
        x, y = n["point"]
        r = _width(n["text"], n["height"]) / 2
        blocked.append((x - r, y - n["height"], x + r, y + n["height"]))
        text((x, y), n["text"], n["height"], "T30-A-NOTE")
    if not indices:
        return ledger

    rows = [("编号", "宽×高", "窗台高", "距墙起点", "中心坐标 (X,Y)")]
    for i in sorted(indices):
        op = plan["openings"][i]
        wall = plan["walls"][op["wall"]]
        x, y = op["point"]
        half, r = op["width"] / 2, wall["thickness"] / 2
        horizontal = wall["start"][1] == wall["end"][1]
        door = op["kind"] == "door"
        tag = ("M" if door else "C") + f"{i + 1:02d}"
        side = 1 if (2 * y >= top + bottom if horizontal else 2 * x >= left + right) else -1

        def at(u, v):
            return (x + u, y + v * side) if horizontal else (x + v * side, y + u)

        # Jamb ticks and one or two rails. No invented handing, swing or wall break.
        for u in (-half, half):
            line(at(u, -r - h * 0.45), at(u, r + h * 0.45))
        for v in (0.0,) if door else (-r * 0.4, r * 0.4):
            line(at(-half, v), at(half, v))
        track(model.AddCircle(_point((x, y)), min(0.32 * h, half * 0.4)), "T30-A-GUIDE")
        label_r = _width(tag, h) / 2 + h * 0.35
        for lane in range(8):
            direction = -1 if lane % 2 else 1
            distance = r + (2.2 if horizontal else 1.3 + label_r / h) * h + (lane // 2) * 2.6 * h
            tx, ty = at(0, direction * distance)
            box = (tx - label_r, ty - h, tx + label_r, ty + h)
            if not any(
                a < box[2] and b < box[3] and c > box[0] and e > box[1] for a, b, c, e in blocked
            ):
                break
        blocked.append(box)
        line((x, y), at(0, direction * (distance - (h if horizontal else label_r))))
        text((tx, ty), tag, h)
        rows.append(
            (
                tag,
                f"{_fmt(op['width'])}×{_fmt(op['height'])}",
                "-" if door else _fmt(op["sill"]),
                _fmt(op["offset"]),
                f"({_fmt(x)}, {_fmt(y)})",
            )
        )

    # Keep the list outside even the outermost note. Cells remain ordinary TEXT.
    cols = [max(b[2] for b in blocked) + 3 * h]
    for column in zip(*rows):
        cols.append(cols[-1] + max(_width(cell, h) for cell in column) + 2 * h)
    grid = "T30-A-GUIDE-LIST"
    pitch = 2.5 * h
    text(((cols[0] + cols[-1]) / 2, top - 1.5 * h), "门窗定位示意 (mm)", h * 1.2)
    y0 = top - 3 * h
    for x in cols:
        line((x, y0), (x, y0 - len(rows) * pitch), grid)
    for i in range(len(rows) + 1):
        line((cols[0], y0 - i * pitch), (cols[-1], y0 - i * pitch), grid)
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            text(
                ((cols[j] + cols[j + 1]) / 2, y0 - (i + 0.5) * pitch),
                cell,
                h,
                "T30-A-GUIDE-TEXT" if i == 0 or j == 0 else grid,
            )
    return ledger
