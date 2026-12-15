"""Prepare millimetre plan geometry only. No loads or design checks."""

from math import atan2, cos, hypot, isfinite, pi, sin

_FIELDS = {
    "columns": ("x", "y", "b", "h"),
    "beams": ("start", "end", "b", "h"),
    "footings": ("x", "y", "b", "h"),
    "slabs": ("x", "y", "b", "h", "t"),
}
_EPS = 1e-6
_COORD = 100_000_000  # Bounds for a local coordinate drawing, in mm.


def _number(value, path, limit=_COORD, positive=False):
    if type(value) not in (float, int) or not (-limit <= value <= limit):
        raise ValueError(f"{path} 必须为有限数且绝对值不超过 {limit} mm")
    if not isfinite(value) or (positive and value <= _EPS):
        raise ValueError(f"{path} 必须为正数")
    return float(value)


def _parse(kind, raw, path):
    fields = _FIELDS[kind]
    if not isinstance(raw, dict) or set(raw) - {*fields, "tag"} or set(fields) - raw.keys():
        raise ValueError(f"{path} 只接受 {', '.join(fields)} 及可选 tag，必填字段不能缺失")
    tag = raw.get("tag", "")
    if (
        not isinstance(tag, str)
        or len(tag) > 48
        or tag != tag.strip()
        or (
            tag
            and (
                not tag[0].isalnum()
                or any(not (ch.isalnum() or ch in " _-.()（）[]【】×") for ch in tag)
            )
        )
    ):
        raise ValueError(f"{path}.tag 须为 48 字以内的普通编号或名称")
    result = {"tag": tag}
    for key in fields:
        val, name = raw[key], f"{path}.{key}"
        if key in ("start", "end"):
            if not isinstance(val, (list, tuple)) or len(val) != 2:
                raise ValueError(f"{name} 须为二维坐标 [x, y]")
            result[key] = [_number(c, name) for c in val]
        elif key in ("x", "y"):
            result[key] = _number(val, name)
        else:
            limit = 20_000 if kind in ("columns", "beams") or key == "t" else 1_000_000
            result[key] = _number(val, name, limit, positive=True)
    return result


def _polygon(item):
    x, y = item["x"], item["y"]
    a, b = item["b"] / 2, item["h"] / 2
    if abs(x) + a > _COORD or abs(y) + b > _COORD:
        raise ValueError("矩形轮廓超出坐标范围")
    return [[x - a, y - b], [x + a, y - b], [x + a, y + b], [x - a, y + b]]


def _interval(pt, unit, col):
    """Signed line distances within an axis-aligned column, including its boundary."""
    low, high = -float("inf"), float("inf")
    for i, (coord, delta) in enumerate(zip(pt, unit)):
        a, b = col["polygon"][0][i], col["polygon"][2][i]
        if abs(delta) < 1e-14:
            if coord < a - _EPS or coord > b + _EPS:
                return None
            continue
        x, y = (a - coord) / delta, (b - coord) / delta
        low, high = max(low, min(x, y)), min(high, max(x, y))
        if low > high + _EPS:
            return None
    return low, high


def _beam(item, columns, path, warnings):
    p, q = item["start"], item["end"]
    dx, dy = q[0] - p[0], q[1] - p[1]
    length = hypot(dx, dy)
    if length <= _EPS:
        raise ValueError(f"{path} 梁的起点和终点不能重合")
    ux, uy = unit = (dx / length, dy / length)
    half = item["b"] / 2
    ends = [None, None]
    for j, col in enumerate(columns):
        a, b = col["polygon"][0], col["polygon"][2]
        hits = [
            i
            for i, pt in enumerate((p, q))
            if all(a[k] - _EPS <= pt[k] <= b[k] + _EPS for k in (0, 1))
        ]
        if len(hits) == 2:
            raise ValueError(f"{path} 两端位于同一柱 columns[{j}]")
        if hits:
            if ends[hits[0]] is not None:
                raise ValueError(f"{path} 梁端同时落在多个柱上")
            ends[hits[0]] = col
        else:
            span = _interval(p, unit, col)
            if span and min(length, span[1]) - max(0, span[0]) > _EPS:
                raise ValueError(f"{path} 轴线穿过中间柱 columns[{j}]，请按跨拆分")
    for i, key in enumerate(("start", "end")):
        if ends[i] is None:
            warnings.append(f"{path}.{key} 未落柱，按输入端点保留，请核对悬挑或次梁连接")

    def clip(offset):
        # Each side of a skew beam can meet a different face of the same column.
        origin = [p[0] - uy * offset, p[1] + ux * offset]
        distances = [0.0, length]
        for i, col in enumerate(ends):
            if col is not None:
                span = _interval(origin, unit, col)
                if not span:
                    raise ValueError(f"{path} 梁边无法与柱相交，请检查梁宽和偏心")
                distances[i] = span[1 - i]
        if distances[1] - distances[0] <= _EPS:
            raise ValueError(f"{path} 裁切后无有效净跨")
        edge = [[origin[0] + ux * s, origin[1] + uy * s] for s in distances]
        if any(abs(v) > _COORD for pt in edge for v in pt):
            raise ValueError(f"{path} 梁边超出坐标范围")
        return edge

    a, b = clip(0.0)
    angle = atan2(dy, dx)
    if angle > pi / 2:
        angle -= pi
    elif angle <= -pi / 2:
        angle += pi
    label = [
        (a[0] + b[0]) / 2 - sin(angle) * (half + 150),
        (a[1] + b[1]) / 2 + cos(angle) * (half + 150),
    ]
    item.update(
        clipped_start=a,
        clipped_end=b,
        edges=[clip(half), clip(-half)],
        angle=angle,
        label_pos=label,
    )


def prepare(spec):
    """Normalize a new dict. Rectangles are centre-based; beam axes keep input direction."""
    if not isinstance(spec, dict) or spec.keys() - _FIELDS.keys():
        raise ValueError("只接受 columns、beams、footings 和 slabs 组成的对象")
    if any(not isinstance(v, list) for v in spec.values()) or not (
        1 <= sum(map(len, spec.values())) <= 1000
    ):
        raise ValueError("各组须为列表，构件总计 1 至 1000 个")
    result = {key: [] for key in _FIELDS}
    result["warnings"] = []
    for kind in _FIELDS:
        seen = set()
        for i, raw in enumerate(spec.get(kind, [])):
            path = f"{kind}[{i}]"
            item = _parse(kind, raw, path)
            if kind == "beams":
                _beam(item, result["columns"], path, result["warnings"])
                points = (item["clipped_start"], item["clipped_end"])
            else:
                points = item["polygon"] = _polygon(item)
            key = tuple(sorted(tuple(round(v, 6) for v in pt) for pt in points))
            if key in seen:
                raise ValueError(f"{path} 与同类构件重复")
            seen.add(key)
            if kind == "columns":
                for j, other in enumerate(result[kind]):
                    if all(
                        abs(item[k] - other[k]) < (item[s] + other[s]) / 2 - _EPS
                        for k, s in (("x", "b"), ("y", "h"))
                    ):
                        raise ValueError(f"{path} 与 columns[{j}] 重叠")
            result[kind].append(item)
    return result
