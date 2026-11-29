"""Draw a transparent, isometric contribution bridge for a profile README."""

from datetime import date
from html import escape
from math import floor, log2


STEP_X, STEP_Y, LAYER_HEIGHT = 34, 14.4, 11.8
LEVELS = (
    ("0", "#edf1f5", "#bec9d5", "#d5dde6", "#9dabbc", "#f9fbfd"),
    ("1–15", "#39be68", "#168344", "#21a257", "#126632", "#72df96"),
    ("16–22", "#4b8cf7", "#2656b7", "#3474da", "#234d9a", "#88b6ff"),
    ("23–34", "#ffd344", "#cd8e14", "#e9b328", "#956811", "#ffeb82"),
    ("35+", "#fa6467", "#ac303d", "#d4464e", "#942934", "#ff9699"),
)
THEMES = {
    "light": ("#1f2328", "#59636e", "#d1d9e0", "#1f2328"),
    "dark": ("#f0f6fc", "#b1bac4", "#3d444d", "#f0f6fc"),
}


def project(x, y, z=0):
    return (x - y) * STEP_X, (x + y) * STEP_Y - z


def layer_count(count):
    if count == 0:
        return 0
    if count <= 15:
        return 1
    if count <= 22:
        return 2
    if count <= 34:
        return 3
    return min(7, 4 + floor(log2(count / 35)))


def fmt(point):
    return ",".join(f"{part:.2f}" for part in point)


def polygon(points, fill, edge="none"):
    vertices = " ".join(map(fmt, points))
    return f'<polygon points="{vertices}" fill="{fill}" stroke="{edge}" stroke-width=".65"/>'


def segment(first, last, color, width=".7"):
    return f'<polyline points="{fmt(first)} {fmt(last)}" fill="none" stroke="{color}" stroke-width="{width}"/>'


def surface(z, gap):
    return [
        project(gap, gap, z), project(1 - gap, gap, z),
        project(1 - gap, 1 - gap, z), project(gap, 1 - gap, z),
    ]


def box(bottom, top, gap, palette):
    _, cap, left, right, rim, _ = palette
    a, b = surface(top, gap), surface(bottom, gap)
    return [
        polygon([a[1], a[2], b[2], b[1]], right, rim),
        polygon([a[2], a[3], b[3], b[2]], left, rim),
        polygon(a, cap, rim),
        segment(a[0], a[1], "#ffffff65"),
        segment(a[0], a[3], "#ffffff65"),
    ]


def stud(x, y, z, palette):
    sx, sy = project(x, y, z)
    _, _, edge, _, rim, top = palette
    return [
        f'<ellipse cx="{sx + .9:.2f}" cy="{sy + .7:.2f}" rx="7.3" ry="3.2" fill="#19293f" opacity=".18"/>',
        f'<ellipse cx="{sx:.2f}" cy="{sy:.2f}" rx="6.6" ry="2.8" fill="{edge}"/>',
        f'<rect x="{sx - 6.6:.2f}" y="{sy - 3.1:.2f}" width="13.2" height="3.1" fill="{edge}"/>',
        f'<ellipse cx="{sx:.2f}" cy="{sy - 3.1:.2f}" rx="6.6" ry="2.8" fill="{top}" stroke="{rim}" stroke-width=".55"/>',
        f'<ellipse cx="{sx - 1.2:.2f}" cy="{sy - 4.1:.2f}" rx="3.96" ry=".39" fill="white" opacity=".4"/>',
    ]


def brick(layers):
    palette = LEVELS[min(4, layers)]
    height = layers * LAYER_HEIGHT
    parts = [f'<g id="brick-{layers}">', *box(-8, 0, .035, LEVELS[0])]
    if layers:
        parts.extend(box(0, height, .08, palette))
        for layer in range(1, layers):
            seam = surface(layer * LAYER_HEIGHT, .08)
            parts.extend([segment(seam[1], seam[2], palette[4]), segment(seam[2], seam[3], palette[4])])
    for x in (.29, .71):
        for y in (.29, .71):
            parts.extend(stud(x, y, height, palette))
    return [*parts, "</g>"]


def label(content, x, y, size, color, anchor="start", weight=500):
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="{size}" '
        f'font-weight="{weight}" text-anchor="{anchor}">{escape(content)}</text>'
    )


def render(history, theme):
    days = [(date.fromisoformat(day), count) for day, count in history["days"]]
    first, last = days[0][0], days[-1][0]
    start_weekday = (first.weekday() + 1) % 7
    tiles = [
        (*divmod((day - first).days + start_weekday, 7), day, count, layer_count(count))
        for day, count in days
    ]
    width = max(1440, min(7000, (tiles[-1][0] + 1) * 34 + 330))
    height = round(width * 690 / 1440)
    bounds = [
        vertex
        for week, weekday, _, _, layers in tiles
        for vertex in (
            project(week, weekday + 1), project(week + 1, weekday),
            project(week, weekday, layers * LAYER_HEIGHT + 4), project(week + 1, weekday + 1, -8),
        )
    ]
    xs, ys = zip(*bounds)
    span_x, span_y = max(xs) - min(xs), max(ys) - min(ys)
    scale = min((width - 155) / span_x, (height - 208) / span_y)
    origin_x = (width - span_x * scale) / 2 - min(xs) * scale
    origin_y = 114 + (height - 208 - span_y * scale) / 2 - min(ys) * scale
    title, secondary, border, legend = THEMES[theme]
    description = f"{len(days)} days from {first} through {last}, with {sum(count for _, count in days):,} contributions."
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
        f'<title id="title">Contribution bridge for @{escape(history["login"])}</title>',
        f'<desc id="description">{description} Every brick stack represents one day.</desc>',
        "<defs>",
    ]
    for layers in sorted({tile[4] for tile in tiles}):
        out.extend(brick(layers))
    out.extend([
        "</defs>",
        '<g font-family="system-ui, sans-serif">',
        label("Contribution bridge", 54, 61, 34, title, weight=720),
        label("@" + history["login"], 54, 88, 17, secondary),
        label(f"{first:%b %d, %Y} – {last:%b %d, %Y}", width - 54, 63, 19, secondary, "end"),
        segment((54, 104), (width - 54, 104), border, "1"),
        f'<g transform="translate({origin_x:.2f} {origin_y:.2f}) scale({scale:.5f})" stroke-linejoin="round">',
    ])
    for week, weekday, day, count, layers in sorted(tiles, key=lambda tile: (tile[0] + tile[1], tile[0])):
        x, y = project(week, weekday)
        unit = "contribution" if count == 1 else "contributions"
        out.append(f'<use href="#brick-{layers}" x="{x:.2f}" y="{y:.2f}"><title>{day.isoformat()} · {count:,} {unit}</title></use>')
    out.append("</g>")

    previous_month = None
    label_interval = max(1, (tiles[-1][0] + 1) // 52)
    for week, _, day, _, _ in tiles:
        month = (day.year, day.month)
        if month != previous_month:
            if previous_month is None or (day.month - 1) % label_interval == 0:
                x, y = project(week + .48, 7.9, -8)
                x = max(24, min(width - 24, origin_x + x * scale))
                y = min(height - 46, origin_y + y * scale + 8)
                out.append(label(f"{day:%b}" if day.month != 1 else f"{day:%b %Y}", x, y, 17, secondary, "middle", 600))
            previous_month = month

    out.append(label("CONTRIBUTIONS PER DAY", 54, height - 43, 15, secondary, weight=680))
    for index, (count_label, color, _, _, edge, _) in enumerate(LEVELS):
        x = 54 + 83 * index
        out.append(f'<rect x="{x}" y="{height - 31}" width="14" height="14" rx="3" fill="{color}" stroke="{edge}" stroke-width=".7"/>')
        out.append(label(count_label, x + 21, height - 19, 17, legend))
    out.extend(["</g>", "</svg>"])
    return "\n".join(out) + "\n"
