"""Draw the 3D figures of the profile page: python3 scripts/draw_profile.py

Plain animated SVG in a light and a dark version, no dependencies.
"""

from pathlib import Path

OUT = Path("assets/3d")
FONT = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": {
        "sky": ("#0f1830", "#0d1117"),
        "glow": "#1f4fa8",
        "ink": "#f0f4ff",
        "muted": "#a3b1cc",
        "board": ("#1c2a4a", "#141f39", "#0f182d"),
        "trace": "#34507f",
        "edge": "#2b3f69",
    },
    "light": {
        "sky": ("#dce7fd", "#f7faff"),
        "glow": "#a9c6ff",
        "ink": "#14203a",
        "muted": "#4c5b78",
        "board": ("#ffffff", "#d5dff2", "#bccae6"),
        "trace": "#b3c4e6",
        "edge": "#c5d2ec",
    },
}
# top, left face, right face
BLUE = ("#7db4f7", "#338ced", "#1f62b0")
NAVY = ("#4a5f8c", "#33466e", "#243353")
WHITE = ("#ffffff", "#eef3fc", "#cbd6ea")
GREEN = ("#7fe0a0", "#2fb85f", "#1f8a44")
ORANGE = ("#ffb38a", "#f47230", "#bb4f18")
AQUA = ("#7fe3cd", "#00b894", "#008a6f")
VIOLET = ("#b3a2f7", "#7c5fe8", "#5a40bd")
PLATE = ("#dfe8fa", "#c0cfec", "#a3b6dc")
RED = "#ff5a5f"


class Scene:
    """Boxes in a fixed parallel projection: x runs right and down, y left and down, z up."""

    def __init__(self, origin, x=(34, 17), y=(-34, 17), z=36):
        self.origin, self.x, self.y, self.z = origin, x, y, z

    def at(self, x, y, z=0.0):
        ox, oy = self.origin
        return (
            round(ox + x * self.x[0] + y * self.y[0], 1),
            round(oy + x * self.x[1] + y * self.y[1] - z * self.z, 1),
        )

    def face(self, corners, fill, extra=""):
        points = " ".join("{},{}".format(*self.at(*c)) for c in corners)
        return f'<polygon points="{points}" fill="{fill}"{extra}/>'

    def box(self, x, y, z, colors):
        (x0, x1), (y0, y1), (z0, z1) = x, y, z
        top, left, right = colors
        return (
            self.face([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top)
            + self.face([(x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)], left)
            + self.face([(x1, y0, z1), (x1, y1, z1), (x1, y1, z0), (x1, y0, z0)], right)
        )

    def on_left(self, x, y, z, words, size, fill, weight=700, anchor="middle"):
        """Text on a left face, which runs along x."""
        px, py = self.at(x, y, z)
        a, b = self.x[0] / 38, self.x[1] / 38
        return (
            f'<text transform="matrix({a:.3f} {b:.3f} 0 1 {px} {py})" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{words}</text>'
        )

    def on_top(self, x, y, z, words, size, fill, weight=800):
        px, py = self.at(x, y, z)
        a, b = self.x[0] / 38, self.x[1] / 38
        c, d = self.y[0] / 38, self.y[1] / 38
        return (
            f'<text transform="matrix({a:.3f} {b:.3f} {c:.3f} {d:.3f} {px} {py})" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="middle">{words}</text>'
        )


def svg(width, height, label, body, style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="{label}" font-family="{FONT}"><style>{style}'
        "@media (prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}"
        f"</style>\n{body}\n</svg>\n"
    )


# --- One object per project. (x, y) is its centre on the board. -----------------------------


def gate(s, x, y):
    """Reply Guard: a reply passes a gate and turns red or green."""
    card = ((x - 0.75, x + 0.75), (y - 0.1, y + 0.1), (0.15, 1.45))
    red = s.box(*card, ("#ffc9c5", "#ff8a85", "#d95f5a"))
    green = s.box(*card, GREEN)
    mark = s.on_left(x, y + 0.1, 0.5, "✕", 26, "#ffffff", 800)
    tick = s.on_left(x, y + 0.1, 0.5, "✓", 26, "#ffffff", 800)
    return (
        s.box((x - 1.4, x - 1.0), (y - 0.5, y + 0.5), (0, 2.1), BLUE)
        + f'<g class="swap">{green}{tick}</g><g class="swap late">{red}{mark}</g>'
        + s.box((x + 1.0, x + 1.4), (y - 0.5, y + 0.5), (0, 2.1), BLUE)
        + s.box((x - 1.6, x + 1.6), (y - 0.7, y + 0.7), (2.1, 2.65), BLUE)
    )


def rack(s, x, y):
    """OpsPulse: a server rack in which one unit reports an incident."""
    parts = [s.box((x - 1, x + 1), (y - 1, y + 1), (0, 3.5), NAVY)]
    for i in range(5):
        z = 0.35 + i * 0.62
        slot = [(x - 0.82, y + 1, z), (x + 0.82, y + 1, z)]
        slot += [(x + 0.82, y + 1, z + 0.42), (x - 0.82, y + 1, z + 0.42)]
        parts.append(s.face(slot, "#141f38"))
        alarm = i == 3
        for k in range(3):
            left = x - 0.66 + k * 0.3
            lamp = [(left, y + 1, z + 0.13), (left + 0.17, y + 1, z + 0.13)]
            lamp += [(left + 0.17, y + 1, z + 0.3), (left, y + 1, z + 0.3)]
            look = f' class="blink" style="animation-delay:-{(i * 3 + k) * 0.37:.2f}s"'
            parts.append(s.face(lamp, RED if alarm else "#5fe39a", ' class="alarm"' if alarm else look))
    return "".join(parts)


def books(s, x, y):
    """ATA RAG: documents, with the passages that were found shining."""
    parts = []
    for i, (color, shift) in enumerate(((VIOLET, 0.0), (AQUA, 0.18), (ORANGE, -0.12), (BLUE, 0.08))):
        z, half = i * 0.52, 1.25
        x0, x1, y0, y1 = x - half + shift, x + half + shift, y - 0.95, y + 0.95
        parts.append(s.box((x0, x1), (y0, y1), (z, z + 0.52), color))
        pages = [(x1, y0 + 0.08, z + 0.42), (x1, y1 - 0.08, z + 0.42)]
        pages += [(x1, y1 - 0.08, z + 0.1), (x1, y0 + 0.08, z + 0.1)]
        parts.append(s.face(pages, "#f3f6fc"))
    for i, (dx, dy) in enumerate(((-0.5, 0.2), (0.35, -0.3), (0.1, 0.5))):
        sheet = s.box((x + dx - 0.3, x + dx + 0.3), (y + dy - 0.05, y + dy + 0.05), (2.3, 3.0), WHITE)
        parts.append(f'<g class="rise" style="animation-delay:-{i * 1.3:.1f}s">{sheet}</g>')
    return "".join(parts)


def bars(s, x, y):
    """AI Evaluation: measured, not guessed."""
    parts = [s.box((x - 1.6, x + 1.6), (y - 0.8, y + 0.8), (0, 0.18), PLATE)]
    for i, (height, color) in enumerate(((0.7, NAVY), (1.25, AQUA), (1.0, VIOLET), (2.1, GREEN))):
        left = x - 1.35 + i * 0.72
        parts.append(s.box((left, left + 0.5), (y - 0.3, y + 0.3), (0.18, 0.18 + height), color))
    return "".join(parts)


def chip(s, theme):
    parts = [s.box((-1.75, 1.75), (-1.75, 1.75), (0, 0.35), NAVY)]
    parts.append(s.box((-1.25, 1.25), (-1.25, 1.25), (0.35, 0.65), BLUE))
    parts.append(s.on_top(-0.32, -0.32 + 0.64, 0.65, "AI", 44, "#ffffff"))
    for i in range(6):
        px, py = ((-0.9, -0.6), (0.8, -0.9), (0.9, 0.7), (-0.8, 0.9), (0.1, -1.0), (1.0, 0.0))[i]
        cube = s.box((px - 0.1, px + 0.1), (py - 0.1, py + 0.1), (0.7, 0.9), BLUE)
        parts.append(f'<g class="rise" style="animation-delay:-{i * 0.65:.2f}s">{cube}</g>')
    return "".join(parts)


STYLE = (
    ".blink{animation:blink 2.4s steps(2,jump-none) infinite}"
    "@keyframes blink{from{opacity:.25}to{opacity:1}}"
    ".alarm{animation:alarm 1s ease-in-out infinite alternate}"
    "@keyframes alarm{from{opacity:.35}to{opacity:1}}"
    ".rise{animation:rise 3.9s ease-out infinite}"
    "@keyframes rise{0%{transform:translateY(14px);opacity:0}25%{opacity:1}"
    "100%{transform:translateY(-46px);opacity:0}}"
    ".swap{animation:swap 5s linear infinite}.late{animation-delay:-2.5s}"
    "@keyframes swap{0%,46%{opacity:1}50%,96%{opacity:0}100%{opacity:1}}"
    ".pulse{animation:pulse 3s linear infinite}"
    "@keyframes pulse{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}"
    ".glow{animation:glow 3s ease-in-out infinite alternate}"
    "@keyframes glow{from{opacity:.45}to{opacity:.85}}"
)


# --- Banner ---------------------------------------------------------------------------------


def banner(t):
    width, height = 1200, 500
    s = Scene((808, 284), x=(30, 15), y=(-30, 15), z=32)
    edge = 6.2
    parts = [
        '<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">'
        f'<stop stop-color="{t["sky"][0]}"/><stop offset="1" stop-color="{t["sky"][1]}"/>'
        '</linearGradient><radialGradient id="glow">'
        f'<stop stop-color="{t["glow"]}"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/>'
        '</radialGradient><linearGradient id="name"><stop stop-color="#338ced"/>'
        '<stop offset="1" stop-color="#8a6bf0"/></linearGradient>'
        f'<clipPath id="frame"><rect width="{width}" height="{height}" rx="20"/></clipPath></defs>',
        f'<g clip-path="url(#frame)"><rect width="{width}" height="{height}" fill="url(#sky)"/>',
        '<ellipse class="glow" cx="808" cy="290" rx="420" ry="240" fill="url(#glow)"/>',
        s.box((-edge, edge), (-edge, edge), (-0.5, 0), t["board"]),
    ]
    for i in range(-5, 6):
        for a, b in (((i, -edge), (i, edge)), ((-edge, i), (edge, i))):
            (ax, ay), (bx, by) = s.at(*a), s.at(*b)
            parts.append(f'<path d="M{ax} {ay}L{bx} {by}" stroke="{t["edge"]}" stroke-width=".7"/>')
    routes = [
        [(0, -1.7), (0, -4), (-2.6, -4)],
        [(1.7, 0), (4, 0), (4, -3.0)],
        [(-1.7, 0), (-4, 0), (-4, 2.8)],
        [(0, 1.7), (0, 4), (2.2, 4)],
    ]
    for i, route in enumerate(routes):
        path = "M" + "L".join("{} {}".format(*s.at(*p)) for p in route)
        parts.append(
            f'<path d="{path}" fill="none" stroke="{t["trace"]}" stroke-width="6" '
            'stroke-linejoin="round"/>'
            f'<path class="pulse" style="animation-delay:-{i * 0.75}s" d="{path}" fill="none" '
            'stroke="#5fb0ff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" '
            'pathLength="100" stroke-dasharray="9 91"/>'
        )
    # Back to front
    parts += [rack(s, -4, -4), gate(s, 4, -4), chip(s, t), books(s, -4, 4), bars(s, 4, 4)]
    parts += [
        f'<text x="64" y="170" font-size="22" fill="{t["muted"]}">Hi, I\'m</text>',
        '<text x="60" y="236" font-size="60" font-weight="800" fill="url(#name)">Murat Can</text>',
        '<text x="60" y="300" font-size="60" font-weight="800" fill="url(#name)">Nergiz</text>',
        f'<text x="64" y="352" font-size="23" font-weight="600" fill="{t["ink"]}">'
        "AI that is checked before it acts</text>",
        f'<text x="64" y="384" font-size="18" fill="{t["muted"]}">'
        "Computer engineering student · Warsaw</text></g>",
    ]
    label = (
        "Murat Can Nergiz, computer engineering student in Warsaw. AI that is checked before it "
        "acts. A 3D circuit board connects an AI chip with a server rack, a checking gate, a "
        "stack of documents and a bar chart."
    )
    return svg(width, height, label, "\n".join(parts), STYLE)


# --- Small pictures for the project table ---------------------------------------------------

ICONS = {"reply-guard": gate, "opspulse": rack, "ata-rag": books, "ai-evaluation": bars}


def icon(t, draw):
    s = Scene((210, 186))
    body = (
        '<defs><radialGradient id="glow">'
        f'<stop stop-color="{t["glow"]}"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/>'
        "</radialGradient></defs>"
        '<ellipse cx="210" cy="180" rx="200" ry="105" fill="url(#glow)" opacity=".55"/>'
        + s.box((-2.2, 2.2), (-2.2, 2.2), (-0.35, 0), t["board"])
        + draw(s, 0, 0)
    )
    return svg(420, 285, "", body, STYLE)


# --- What I work with -----------------------------------------------------------------------

LAYERS = [
    ("Models", "LoRA fine-tuning, MLX, RAG, LangGraph agents", BLUE),
    ("Evaluation", "Langfuse, own metrics, bootstrap intervals, pytest", GREEN),
    ("Backend", "Python, FastAPI, PostgreSQL + pgvector", VIOLET),
    ("Delivery", "Docker, GitHub Actions, n8n", ORANGE),
]


def stack(t):
    width, height, step = 1200, 520, 88
    parts = [
        '<defs><radialGradient id="glow">'
        f'<stop stop-color="{t["glow"]}"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/>'
        "</radialGradient></defs>"
        '<ellipse cx="300" cy="250" rx="300" ry="215" fill="url(#glow)" opacity=".5"/>'
    ]
    for i in reversed(range(len(LAYERS))):
        name, tools, color = LAYERS[i]
        s = Scene((300, 2 + i * step))
        plate = s.box((-3, 3), (-3, 3), (-3.9, -3.45), color)
        dots = "".join(
            s.box((a - 0.28, a + 0.28), (b - 0.28, b + 0.28), (-3.45, -3.3), (color[1], color[1], color[2]))
            for a in (-2, 0, 2)
            for b in (-2, 0, 2)
        )
        x, y = s.at(3, -3, -3.6)
        parts.append(
            f'<g class="float" style="animation-delay:-{i * 0.7:.1f}s">{plate}{dots}</g>'
            f'<path d="M{x + 8} {y}H560" stroke="{t["muted"]}" stroke-width="1.5"/>'
            f'<circle cx="560" cy="{y}" r="4" fill="{color[1]}"/>'
            f'<text x="582" y="{y - 4}" font-size="25" font-weight="700" fill="{t["ink"]}">{name}</text>'
            f'<text x="582" y="{y + 24}" font-size="20" fill="{t["muted"]}">{tools}</text>'
        )
    style = (
        ".float{animation:float 4s ease-in-out infinite alternate}"
        "@keyframes float{from{transform:translateY(-3px)}to{transform:translateY(5px)}}"
    )
    label = "Four layers. " + " ".join(f"{name}: {tools}." for name, tools, _ in LAYERS)
    return svg(width, height, label, "\n".join(parts), style)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        (OUT / f"banner-{name}.svg").write_text(banner(theme), encoding="utf-8")
        (OUT / f"stack-{name}.svg").write_text(stack(theme), encoding="utf-8")
        for project, draw in ICONS.items():
            (OUT / f"{project}-{name}.svg").write_text(icon(theme, draw), encoding="utf-8")
    print(*sorted(p.name for p in OUT.iterdir()))
