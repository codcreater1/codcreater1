"""Draw the numbers and the project cards of the profile page: python3 scripts/draw_cards.py

Plain animated SVG in a light and a dark version, no dependencies. The scenes are small versions
of the figures in the README of each project.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

Theme = dict[str, Any]
Colors = tuple[str, str, str]
Point = Sequence[float]

OUT = Path(__file__).resolve().parents[1] / "assets" / "3d"
FONT = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES: dict[str, Theme] = {
    "light": {
        "sky": ("#cddcfa", "#f3f7ff"),
        "grid": "#b7c9ee",
        "surface": "#ffffff",
        "ink": "#14203a",
        "muted": "#4c5b78",
        "hairline": "#dfe4ec",
        "accent": "#257de0",
        "trace": "#94abd8",
        "tile": ("#ffffff", "#d5dff2", "#bccae6"),
        "off": ("#e6ecf7", "#c9d4e8", "#b3c0d8"),
    },
    "dark": {
        "sky": ("#111a30", "#0d1117"),
        "grid": "#1d2946",
        "surface": "#0d1117",
        "ink": "#f0f4ff",
        "muted": "#a3b1cc",
        "hairline": "#2a2f37",
        "accent": "#338ced",
        "trace": "#3d5a8f",
        "tile": ("#24335a", "#1a2646", "#131d37"),
        "off": ("#33425f", "#27334d", "#1e283f"),
    },
}
# top, front, side
BLUE = ("#7db4f7", "#338ced", "#1f62b0")
NAVY = ("#4a5f8c", "#33466e", "#243353")
WHITE = ("#ffffff", "#f3f6fc", "#c9d3e6")
GREEN = ("#7fe0a0", "#2fb85f", "#1f8a44")
ORANGE = ("#ffb38a", "#f47230", "#bb4f18")
VIOLET = ("#b3a2f7", "#7c5fe8", "#5a40bd")
RED = ("#ffb1ad", "#e5534b", "#b3352e")
PAPER_INK, PAPER_MUTED = "#1b2333", "#5c6880"


class Scene:
    """Boxes in a fixed parallel projection: x runs right, y towards the reader, z up."""

    def __init__(
        self,
        origin: tuple[float, float],
        x: tuple[float, float] = (46, 8),
        y: tuple[float, float] = (-26, 22),
        z: float = 44,
    ) -> None:
        self.origin, self.x, self.y, self.z = origin, x, y, z

    def at(self, x: float, y: float, z: float = 0.0) -> tuple[float, float]:
        ox, oy = self.origin
        return (
            round(ox + x * self.x[0] + y * self.y[0], 1),
            round(oy + x * self.x[1] + y * self.y[1] - z * self.z, 1),
        )

    def face(self, corners: Sequence[Point], fill: str, extra: str = "") -> str:
        points = " ".join("{},{}".format(*self.at(*c)) for c in corners)
        return f'<polygon points="{points}" fill="{fill}"{extra}/>'

    def box(self, x: Point, y: Point, z: Point, colors: Colors) -> str:
        (x0, x1), (y0, y1), (z0, z1) = x, y, z
        top, front, side = colors
        return (
            self.face([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top)
            + self.face([(x1, y0, z1), (x1, y1, z1), (x1, y1, z0), (x1, y0, z0)], side)
            + self.face([(x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)], front)
        )

    def write(
        self, x: float, y: float, z: float, words: str, size: float, fill: str, weight: int = 400, anchor: str = "start"
    ) -> str:
        """Text lying on a front face."""
        px, py = self.at(x, y, z)
        slope = round(self.x[1] / self.x[0], 3)
        return (
            f'<text transform="matrix(1 {slope} 0 1 {px} {py})" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{words}</text>'
        )

    def line(self, points: Sequence[Point], stroke: str, width: float = 2, extra: str = "") -> str:
        path = "M" + "L".join("{} {}".format(*self.at(*p)) for p in points)
        return (
            f'<path d="{path}" fill="none" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round"{extra}/>'
        )

    def trace(self, points: Sequence[Point], color: str, light: str, delay: float = 0.0) -> str:
        """A line on the floor with a light running along it."""
        pulse = f' class="pulse" style="animation-delay:-{delay}s" pathLength="100" stroke-dasharray="10 90"'
        return self.line(points, color, 6) + self.line(points, light, 6, pulse)


def person(s: Scene, x: float, y: float, colors: Colors) -> str:
    """A figure made of a box and a ball."""
    px, py = s.at(x, y, 2.05)
    return (
        s.box((x - 0.42, x + 0.42), (y - 0.3, y + 0.3), (0, 1.5), colors)
        + f'<circle cx="{px}" cy="{py}" r="19" fill="#f2c6a0"/>'
        f'<path d="M{px - 19} {py}a19 19 0 0 1 38 0q-19 -12 -38 0" fill="#4b3326"/>'
    )


STYLE = (
    ".pulse{animation:pulse 3.2s linear infinite}"
    "@keyframes pulse{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}"
    ".blink{animation:blink 2.4s ease-in-out infinite alternate}"
    "@keyframes blink{from{opacity:.3}to{opacity:1}}"
    ".hover{animation:hover 3s ease-in-out infinite alternate}"
    "@keyframes hover{from{transform:translateY(3px)}to{transform:translateY(-6px)}}"
)


def svg(width: float, height: int, words: str, body: str, style: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="{words}" font-family="{FONT}"><style>{style}'
        "@media (prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}"
        f"</style>\n{body}\n</svg>\n"
    )


def save(figures: dict[str, Callable[[Theme], str]]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in figures.items():
        for theme, colors in THEMES.items():
            (OUT / f"{name}-{theme}.svg").write_text(draw(colors), encoding="utf-8")


# --- Cards of the project table -------------------------------------------------------------

WIDTH, HEIGHT = 560, 300
BELT = ("#46526b", "#2f394e", "#263044")


def scaled(origin: tuple[float, float], k: float) -> Scene:
    return Scene(origin, x=(46 * k, 8 * k), y=(-26 * k, 22 * k), z=44 * k)


def framed(t: Theme, s: Scene, size: tuple[int, int], parts: list[str], style: str, words: str = "") -> str:
    """A scene on a grid floor inside a rounded frame."""
    width, height = size
    floor = [s.line([(i, -14, -0.6), (i, 14, -0.6)], t["grid"], 1) for i in range(-24, 25, 2)]
    floor += [s.line([(-24, i, -0.6), (24, i, -0.6)], t["grid"], 1) for i in range(-14, 15, 2)]
    body = [
        '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
        f'<stop stop-color="{t["sky"][0]}"/><stop offset="1" stop-color="{t["sky"][1]}"/>'
        f'</linearGradient><clipPath id="frame"><rect width="{width}" height="{height}" rx="16"/>'
        "</clipPath></defs>",
        f'<g clip-path="url(#frame)"><rect width="{width}" height="{height}" fill="url(#sky)"/>',
        *floor,
        *parts,
        "</g>",
    ]
    return svg(width, height, words, "\n".join(body), STYLE + style)


def move(s: Scene, name: str, start: float, end: float, seconds: float) -> str:
    """Keyframes that carry an object along x and fade it at both ends."""

    def shift(x: float) -> str:
        return f"transform:translate({x * s.x[0]:.0f}px,{x * s.x[1]:.0f}px)"

    return (
        f".{name}{{animation:{name} {seconds}s linear infinite}}"
        f"@keyframes {name}{{0%{{{shift(start)};opacity:0}}8%,92%{{opacity:1}}"
        f"100%{{{shift(end)};opacity:0}}}}"
    )


def posts(s: Scene, x: float, colors: Colors, height: float, back: bool) -> str:
    y = (-1.75, -1.35) if back else (1.35, 1.75)
    return s.box((x - 0.25, x + 0.25), y, (-0.55, height), colors)


def beam(s: Scene, x: float, colors: Colors, height: float, half: float = 0.8) -> str:
    return s.box((x - half, x + half), (-1.85, 1.85), (height, height + 0.6), colors)


def reply_guard(t: Theme) -> str:
    """Replies pass one gate. Before it they are white, after it green or red."""
    s = scaled((280, 196), 0.9)
    seconds = 9.0

    def bubble(colors: Colors, mark: str) -> str:
        shape = s.box((-0.95, 0.95), (-0.14, 0.14), (0.45, 1.85), colors)
        shape += s.face([(-0.55, 0.14, 0.47), (0.0, 0.14, 0.47), (-0.55, 0.14, 0.08)], colors[1])
        if mark:
            return shape + s.write(0, 0.14, 0.88, mark, 34, "#ffffff", 800, "middle")
        for z, end in ((1.4, 0.6), (1.08, 0.3), (0.76, 0.5)):
            row = [(-0.7, 0.14, z), (end, 0.14, z), (end, 0.14, z + 0.14), (-0.7, 0.14, z + 0.14)]
            shape += s.face(row, "#b9c6dd")
        return shape

    parts = [s.box((-9, 9), (-1.1, 1.1), (-0.55, 0), BELT)]
    parts += [s.line([(x, -1.1, 0), (x, 1.1, 0)], BELT[2], 2) for x in range(-8, 9)]
    parts.append(posts(s, 0, BLUE, 2.5, True))
    for i, (colors, mark) in enumerate(((GREEN, "✓"), (RED, "✕"), (GREEN, "✓"))):
        delay = f' style="animation-delay:-{i * seconds / 3:.1f}s"'
        parts.append(
            f'<g class="pass"{delay}><g class="before"{delay}>{bubble(WHITE, "")}</g>'
            f'<g class="after"{delay}>{bubble(colors, mark)}</g></g>'
        )
    scan = [(0, -1.35, 0), (0, 1.35, 0), (0, 1.35, 2.5), (0, -1.35, 2.5)]
    parts += [s.face(scan, "#5fb0ff", ' class="scan"'), posts(s, 0, BLUE, 2.5, False), beam(s, 0, BLUE, 2.5)]
    style = move(s, "pass", -7.2, 7.2, seconds) + (
        ".scan{opacity:.35}"
        f".before{{animation:before {seconds}s linear infinite}}.after{{animation:after {seconds}s linear infinite}}"
        "@keyframes before{0%,50%{opacity:1}50.1%,100%{opacity:0}}"
        "@keyframes after{0%,50%{opacity:0}50.1%,100%{opacity:1}}"
    )
    return framed(t, s, (WIDTH, HEIGHT), parts, style)


def opspulse(t: Theme) -> str:
    """A rack reports a crash, a gate checks the analysis, a draft pull request follows."""
    s = scaled((280, 186), 0.95)
    parts = [
        s.trace([(-4, 0, -0.05), (0, 0, -0.05)], t["trace"], "#ff8f8a"),
        s.trace([(0, 0, -0.05), (4, 0, -0.05)], t["trace"], "#5fe39a", 1.6),
    ]
    for x in (-4, 0, 4):
        parts.append(s.box((x - 1.5, x + 1.5), (-1.6, 1.6), (-0.3, 0), t["tile"]))
        if x == -4:
            parts.append(s.box((x - 0.95, x + 0.95), (-0.9, 0.9), (0, 2.9), NAVY))
            for i in range(4):
                z = 0.25 + i * 0.64
                slot = [(x - 0.8, 0.9, z), (x + 0.8, 0.9, z), (x + 0.8, 0.9, z + 0.46), (x - 0.8, 0.9, z + 0.46)]
                parts.append(s.face(slot, "#141f38"))
                for k in range(3):
                    a = x - 0.62 + k * 0.45
                    lamp = [
                        (a, 0.9, z + 0.13),
                        (a + 0.27, 0.9, z + 0.13),
                        (a + 0.27, 0.9, z + 0.33),
                        (a, 0.9, z + 0.33),
                    ]
                    delay = 0 if i == 2 else round((i * 3 + k) * 0.37, 2)
                    look = f' class="blink" style="animation-delay:-{delay}s"'
                    parts.append(s.face(lamp, "#ff5a5f" if i == 2 else "#5fe39a", look))
        elif x == 0:
            scan = [(0, -0.9, 0), (0, 0.9, 0), (0, 0.9, 2.2), (0, -0.9, 2.2)]
            parts += [
                s.box((-0.35, 0.35), (-1.35, -0.9), (0, 2.2), GREEN),
                s.face(scan, "#5fe39a", ' class="blink"'),
                s.box((-0.35, 0.35), (0.9, 1.35), (0, 2.2), GREEN),
                s.box((-0.8, 0.8), (-1.55, 1.55), (2.2, 2.85), GREEN),
            ]
        else:
            sheet = s.box((x - 1.0, x + 1.0), (-0.15, 0.15), (0.1, 2.6), WHITE)
            for i, (color, width) in enumerate(((RED[1], 1.1), (GREEN[1], 1.4), (GREEN[1], 0.8), (GREEN[1], 1.2))):
                z = 1.95 - i * 0.5
                row = [(x - 0.7, 0.15, z), (x - 0.7 + width, 0.15, z), (x - 0.7 + width, 0.15, z + 0.24)]
                sheet += s.face([*row, (x - 0.7, 0.15, z + 0.24)], color)
            parts.append(f'<g class="hover">{sheet}</g>')
    return framed(t, s, (WIDTH, HEIGHT), parts, "")


def ata_rag(t: Theme) -> str:
    """Pages found by meaning, by an exact word or by both."""
    s = scaled((290, 162), 0.98)
    meaning = {(4, 2): 1.0, (5, 2): 1.4, (5, 3): 2.4, (6, 3): 2.0, (6, 2): 1.1, (4, 3): 0.9, (7, 4): 0.7}
    words = {(1, 1): 0.9, (9, 1): 1.1, (11, 4): 0.8, (2, 4): 0.7}
    both = {(5, 3), (6, 3)}
    parts = [s.box((-4.9, 4.7), (-2.6, 2.5), (-0.35, 0), t["tile"])]
    for row in range(6):
        for column in range(13):
            x, y, place = -4.6 + column * 0.7, -2.3 + row * 0.78, (column, row)
            height = meaning.get(place, words.get(place, 0.16))
            colors = GREEN if place in both else BLUE if place in meaning else ORANGE if place in words else t["off"]
            block = s.box((x, x + 0.52), (y, y + 0.56), (0, height), colors)
            if height > 0.5:
                delay = round((column * 3 + row * 5) % 7 * 0.8, 1)
                block = f'<g class="grow" style="animation-delay:-{delay}s">{block}</g>'
            parts.append(block)
    style = (
        ".grow{animation:grow 5.6s ease-in-out infinite}"
        "@keyframes grow{0%,30%,100%{transform:translateY(0)}15%{transform:translateY(-10px)}}"
    )
    return framed(t, s, (WIDTH, HEIGHT), parts, style)


def ai_evaluation(t: Theme) -> str:
    """One cube per test case; the ones that missed a check stand out."""
    s = scaled((285, 160), 1.0)
    missed = {(3, 3), (8, 1), (10, 4)}
    parts = [s.box((-4.75, 4.6), (-2.6, 2.55), (-0.4, 0), t["tile"])]
    for row in range(6):
        for column in range(13):
            x, y, bad = -4.45 + column * 0.7, -2.3 + row * 0.78, (column, row) in missed
            lift = 0.95 if bad else 0.0
            cube = s.box((x, x + 0.5), (y, y + 0.56), (lift, lift + 0.44), RED if bad else GREEN)
            look, delay = ("hover", column * 0.3) if bad else ("wave", (column + row) * 0.18)
            parts.append(f'<g class="{look}" style="animation-delay:{delay - 6:.2f}s">{cube}</g>')
    style = (
        ".wave{animation:wave 6s ease-in-out infinite}"
        "@keyframes wave{0%,12%,100%{transform:translateY(0)}6%{transform:translateY(-11px)}}"
    )
    return framed(t, s, (WIDTH, HEIGHT), parts, style)


def gated_video(t: Theme) -> str:
    """Film frames pass two automatic gates and then a person."""
    s = scaled((268, 200), 0.8)

    def film(sky: str, hill: str) -> str:
        y = 0.16
        parts = [s.box((-1.05, 1.05), (-y, y), (0.1, 1.72), NAVY)]
        parts.append(s.face([(-0.88, y, 0.4), (0.88, y, 0.4), (0.88, y, 1.44), (-0.88, y, 1.44)], sky))
        parts.append(s.face([(-0.88, y, 0.4), (0.88, y, 0.4), (0.88, y, 0.62), (0.2, y, 0.95), (-0.88, y, 0.6)], hill))
        mx, my = s.at(0.5, y, 1.2)
        parts.append(f'<circle cx="{mx}" cy="{my}" r="6" fill="#fff3c9"/>')
        for z in (0.2, 1.52):
            for k in range(6):
                a = -0.9 + k * 0.32
                hole = [(a, y, z), (a + 0.16, y, z), (a + 0.16, y, z + 0.12), (a, y, z + 0.12)]
                parts.append(s.face(hole, "#c7d2e8"))
        return "".join(parts)

    gates = ((-3.9, BLUE), (0.1, BLUE), (4.1, ORANGE))
    seconds, frames = (
        12.0,
        (("#27407a", "#1b2c57"), ("#f0a15e", "#b7643a"), ("#4fa3c7", "#2c6f58"), ("#7a5bb0", "#46327a")),
    )
    parts = [s.box((-10, 10), (-1.1, 1.1), (-0.55, 0), BELT)]
    parts += [s.line([(x, -1.1, 0), (x, 1.1, 0)], BELT[2], 2) for x in range(-9, 10)]
    parts += [posts(s, x, colors, 2.3, True) for x, colors in gates]
    for i, (sky, hill) in enumerate(frames):
        parts.append(f'<g class="roll" style="animation-delay:-{i * seconds / len(frames):.1f}s">{film(sky, hill)}</g>')
    for x, colors in gates:
        parts += [posts(s, x, colors, 2.3, False), beam(s, x, colors, 2.3, 0.9)]
    parts.append(person(s, 5.5, 2.5, ORANGE))
    return framed(t, s, (WIDTH, HEIGHT), parts, move(s, "roll", -8.6, 8.8, seconds))


def coordinator(t: Theme) -> str:
    """A workflow sorts letters into four lanes."""
    s = scaled((214, 146), 0.6)

    def letter(x: float, y: float) -> str:
        flap = [(x - 0.75, y - 0.5, 0.12), (x, y + 0.1, 0.12), (x + 0.75, y - 0.5, 0.12)]
        return s.box((x - 0.75, x + 0.75), (y - 0.5, y + 0.5), (0, 0.12), WHITE) + s.line(flap, "#8fa0be", 2)

    parts = [s.box((-11, -2.2), (-0.8, 0.8), (-0.4, 0), BELT)]
    for i in range(3):
        parts.append(f'<g class="arrive" style="animation-delay:-{i * 1.5}s">{letter(0, 0)}</g>')
    parts += [
        s.box((-2.4, 0.8), (-5.4, 5.4), (-0.4, 1.7), VIOLET),
        s.box((-1.7, 0.1), (-4.5, 4.5), (1.7, 2.05), VIOLET),
    ]
    for i, (y, colors) in enumerate(((-4.2, GREEN), (-1.4, BLUE), (1.4, ORANGE), (4.2, RED))):
        parts.append(s.box((0.8, 8.0), (y - 0.75, y + 0.75), (-0.4, 0), BELT))
        for k in range(2):
            parts.append(f'<g class="leave" style="animation-delay:-{i * 1.1 + k * 2.6:.1f}s">{letter(0, y)}</g>')
        parts.append(s.box((7.6, 9.4), (y - 1.0, y + 1.0), (-0.4, 0.6), colors))
    return framed(t, s, (WIDTH, HEIGHT), parts, move(s, "arrive", -9.4, -2.6, 4.5) + move(s, "leave", 1.6, 7.0, 5.2))


# --- Numbers --------------------------------------------------------------------------------
# reply-guard: README, unseen sentence patterns. AI-Evaluation: 102 + 50 cases.
# OpsPulse: docs/MEASUREMENTS.md, held-out cases. ata-rag: README.
NUMBERS = [
    ("0.06 → 0.72", "F1 before and after training", "Reply Guard, unseen patterns"),
    ("152", "test cases run in CI", "AI Evaluation, two systems"),
    ("21 of 21", "quotes exist in the code", "OpsPulse, held-out cases"),
    ("4 languages", "answers link their sources", "ATA RAG, one shared index"),
]


def small_bars(s: Scene, x: float) -> str:
    """Drawn to scale: 0.06 and 0.72."""
    return s.box((x - 1.0, x - 0.2), (-0.45, 0.45), (0, 0.06 * 3.2), NAVY) + s.box(
        (x + 0.2, x + 1.0), (-0.45, 0.45), (0, 0.72 * 3.2), BLUE
    )


def small_cubes(s: Scene, x: float) -> str:
    parts = []
    for level in range(3):
        for row in range(3 - level):
            for column in range(4 - level):
                a, b = x - 1.15 + column * 0.6 + level * 0.3, -0.85 + row * 0.6 + level * 0.3
                parts.append(s.box((a, a + 0.48), (b, b + 0.48), (level * 0.52, level * 0.52 + 0.44), GREEN))
    return "".join(parts)


def small_quote(s: Scene, x: float) -> str:
    sheet = s.box((x - 0.95, x + 0.95), (-0.14, 0.14), (0.05, 2.2), WHITE)
    for i, end in enumerate((0.6, 0.35, 0.65, 0.1)):
        z = 1.72 - i * 0.42
        row = [(x - 0.7, 0.14, z), (x + end, 0.14, z), (x + end, 0.14, z + 0.2), (x - 0.7, 0.14, z + 0.2)]
        sheet += s.face(row, "#5fcf8a" if i == 1 else "#c3cde0")
    px, py = s.at(x + 0.85, 0.3, 0.35)
    tick = (
        f'<path d="M{px - 8} {py}l6 7l11 -13" fill="none" stroke="#ffffff" stroke-width="4.5" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return sheet + f'<circle cx="{px}" cy="{py}" r="18" fill="{GREEN[1]}"/>' + tick


def small_books(s: Scene, x: float) -> str:
    parts = []
    for i, (colors, shift) in enumerate(((VIOLET, 0.0), (GREEN, 0.16), (ORANGE, -0.1), (BLUE, 0.08))):
        z = i * 0.5
        parts.append(s.box((x - 1.1 + shift, x + 1.1 + shift), (-0.75, 0.75), (z, z + 0.5), colors))
        side = x + 1.1 + shift
        parts.append(
            s.face(
                [(side, -0.68, z + 0.4), (side, 0.68, z + 0.4), (side, 0.68, z + 0.1), (side, -0.68, z + 0.1)],
                "#f3f6fc",
            )
        )
    return "".join(parts)


def numbers(t: Theme) -> str:
    size = (1200, 380)
    parts = []
    for i, (draw, (value, what, source)) in enumerate(
        zip((small_bars, small_cubes, small_quote, small_books), NUMBERS)
    ):
        middle = 150 + i * 300
        s = Scene((middle, 300), z=38)
        plate = s.box((-1.9, 1.9), (-1.35, 1.35), (-0.3, 0), t["tile"])
        parts.append(
            f'{plate}<g class="hover" style="animation-delay:-{i * 0.8:.1f}s">{draw(s, 0)}</g>'
            f'<g text-anchor="middle" fill="{t["ink"]}">'
            f'<text x="{middle}" y="74" font-size="43" font-weight="800">{value}</text>'
            f'<text x="{middle}" y="112" font-size="21" font-weight="600">{what}</text>'
            f'<text x="{middle}" y="140" font-size="18" fill="{t["muted"]}">{source}</text></g>'
        )
    words = " ".join(f"{value}: {what} ({source})." for value, what, source in NUMBERS)
    return framed(t, Scene((600, 300)), size, parts, "", words)


if __name__ == "__main__":
    save(
        {
            "numbers": numbers,
            "card-reply-guard": reply_guard,
            "card-opspulse": opspulse,
            "card-ata-rag": ata_rag,
            "card-ai-evaluation": ai_evaluation,
            "card-gated-video": gated_video,
            "card-coordinator": coordinator,
        }
    )
