#!/usr/bin/env python3
"""Build the SVG artwork used by the profile README.

Run from the repository root:

    uv run --with fonttools --with brotli --with uharfbuzz python assets/src/build.py

It writes assets/header-{dark,light}.svg and assets/button-*-{dark,light}.svg.
All text is drawn as outlines from Philosopher (SIL Open Font License 1.1, see
fonts/OFL.txt), so GitHub shows the same letterforms on every device without
loading a font. Colours, type and the two crossing ribbons follow the
elprince.net hero.
"""

from __future__ import annotations

import io
import math
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
OUT = HERE.parent

# --- Content (keep in step with elprince.net) --------------------------------

NAME = "Mohammad El Prince"
TITLE = "Agentic AI Software Engineer"
# The red ribbon sits behind and runs right to left; the dark one crosses in front.
RIBBON_BACK = [
    "AI Engineer",
    "Software Engineer",
    "AWS Serverless",
    "RAG & Agentic Systems",
    "TypeScript",
    "Python",
    "Full-Stack Developer",
]
RIBBON_FRONT = [
    "Problem Solver",
    "Cloud Architect",
    "Type-Safe Systems",
    "Production AI",
    "End-to-End Ownership",
    "More Than an Engineer",
]
BUTTONS = [
    # key, label, icon, primary, icon after the label
    ("work", "View my work", "arrow", True, True),
    ("resume", "Resume", "document", False, False),
    ("linkedin", "LinkedIn", "linkedin", False, False),
    ("email", "Email", "mail", False, False),
]

# --- Design tokens (src/content/tokens.ts and globals.css on elprince.net) ---

THEMES = {
    "dark": {
        "bg": "#000000",
        "frame": "#242424",
        "glow_opacity": 0.30,
        # .text-gradient-rose
        "name": ("#c13b68", "#d4547e", "#f0adc3"),
        "title": "#a1a1aa",
        "back_band": "#dc2260",
        "back_text": "#ffffff",
        "front_band": "#141414",
        "front_border": "#242424",
        "front_text": "#a1a1aa",
        "shadow": "#000000",
        "shadow_opacity": 0.7,
        "primary_bg": "#d4547e",
        "primary_fg": "#0a0a0a",
        "secondary_bg": "#0a0a0a",
        "secondary_border": "#3f3f46",
        "secondary_fg": "#a1a1aa",
    },
    "light": {
        "bg": "#ffffff",
        "frame": "#e5e7eb",
        "glow_opacity": 0.14,
        # The light theme deepens the rose so the whole name stays above 3:1 on white.
        "name": ("#a83d62", "#c13b68", "#d4547e"),
        "title": "#4b5563",
        "back_band": "#dc2260",
        "back_text": "#ffffff",
        "front_band": "#ffffff",
        "front_border": "#e5e7eb",
        "front_text": "#4b5563",
        "shadow": "#0f172a",
        "shadow_opacity": 0.18,
        "primary_bg": "#a83d62",
        "primary_fg": "#ffffff",
        "secondary_bg": "#ffffff",
        "secondary_border": "#d1d5db",
        "secondary_fg": "#4b5563",
    },
}
ROSE = "#d4547e"

# Heroicons v1 solid 20px (MIT), the set elprince.net uses through react-icons,
# and the Simple Icons LinkedIn mark (CC0).
ICONS = {
    "arrow": (20, '<path fill-rule="evenodd" clip-rule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z"/>'),
    "document": (20, '<path fill-rule="evenodd" clip-rule="evenodd" d="M4 4a2 2 0 012-2h4.586A2 2 0 0112 2.586L15.414 6A2 2 0 0116 7.414V16a2 2 0 01-2 2H6a2 2 0 01-2-2V4zm2 6a1 1 0 011-1h6a1 1 0 110 2H7a1 1 0 01-1-1zm1 3a1 1 0 100 2h6a1 1 0 100-2H7z"/>'),
    "mail": (20, '<path d="M2.003 5.884L10 9.882l7.997-3.998A2 2 0 0016 4H4a2 2 0 00-1.997 1.884z"/><path d="M18 8.118l-8 4-8-4V14a2 2 0 002 2h12a2 2 0 002-2V8.118z"/>'),
    "linkedin": (24, '<path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>'),
}


def num(value: float, places: int = 2) -> str:
    text = f"{value:.{places}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return "0" if text in ("", "-0") else text


class Font:
    """A face that HarfBuzz shapes (kerning, ligatures) and fontTools outlines."""

    def __init__(self, filename: str, key: str) -> None:
        source = TTFont(HERE / "fonts" / filename)
        source.flavor = None  # WOFF2 to a plain sfnt that HarfBuzz can read
        buffer = io.BytesIO()
        source.save(buffer)
        data = buffer.getvalue()
        self.key = key
        self.tt = TTFont(io.BytesIO(data))
        self.upem = self.tt["head"].unitsPerEm
        self.cap = self.tt["OS/2"].sCapHeight or round(self.upem * 0.7)
        self.glyphs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.index = {name: i for i, name in enumerate(self.order)}
        self._hb = hb.Font(hb.Face(data))

    def shape(self, text: str) -> list[tuple[str, int]]:
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self._hb, buf, {"kern": True, "liga": True})
        return [(self.order[i.codepoint], p.x_advance) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]

    def width(self, text: str, size: float, tracking: float = 0.0) -> float:
        glyphs = self.shape(text)
        units = sum(advance for _, advance in glyphs) + tracking * self.upem * max(len(glyphs) - 1, 0)
        return units * size / self.upem

    def cap_height(self, size: float) -> float:
        return self.cap * size / self.upem

    def path(self, text: str, size: float, x: float, baseline: float, tracking: float = 0.0) -> str:
        """Outline one line of text as a single path in document coordinates."""
        scale = size / self.upem
        pen = SVGPathPen(self.glyphs, ntos=num)
        cursor = 0.0
        for name, advance in self.shape(text):
            transform = (scale, 0, 0, -scale, x + cursor * scale, baseline)
            self.glyphs[name].draw(TransformPen(pen, transform))
            cursor += advance + tracking * self.upem
        return pen.getCommands()

    def glyph_path(self, name: str) -> str:
        pen = SVGPathPen(self.glyphs, ntos=lambda v: num(v, 0))
        self.glyphs[name].draw(pen)
        return pen.getCommands()

    def ink_middle(self, text: str) -> float:
        """Vertical middle of the inked glyphs, in font units above the baseline."""
        lows, highs = [], []
        for name, _ in self.shape(text):
            pen = BoundsPen(self.glyphs)
            self.glyphs[name].draw(pen)
            if pen.bounds:
                lows.append(pen.bounds[1])
                highs.append(pen.bounds[3])
        return (min(lows) + max(highs)) / 2


BOLD = Font("Philosopher-700-latin.woff2", "b")
REGULAR = Font("Philosopher-400-latin.woff2", "r")


class Glyphs:
    """Defines each glyph once per file so repeated ribbon text stays small."""

    def __init__(self) -> None:
        self.defs: dict[str, str | None] = {}

    def use(self, font: Font, name: str) -> str | None:
        gid = f"{font.key}{font.index[name]}"
        if gid not in self.defs:
            d = font.glyph_path(name)
            self.defs[gid] = f'<path id="{gid}" d="{d}"/>' if d else None
        return gid if self.defs[gid] else None

    def render(self) -> str:
        return "".join(d for d in self.defs.values() if d)


def text_uses(glyphs: Glyphs, font: Font, text: str, size: float, x: float, baseline: float, tracking: float = 0.0) -> str:
    scale = size / font.upem
    cursor = 0.0
    uses = []
    for name, advance in font.shape(text):
        gid = glyphs.use(font, name)
        if gid:
            uses.append(f'<use href="#{gid}" x="{num(cursor, 0)}"/>')
        cursor += advance + tracking * font.upem
    return (
        f'<g transform="translate({num(x)} {num(baseline)}) scale({num(scale, 5)} {num(-scale, 5)})">'
        f'{"".join(uses)}</g>'
    )


def ribbon(glyphs: Glyphs, rid: str, items: list[str], center_y: float, angle: float,
           band: str, border: str | None, text: str, shadow: bool) -> tuple[str, str, float]:
    """One marquee band. Returns (defs, body, loop length)."""
    size = 17.0
    tracking = 0.15  # tracking-[0.15em]
    gap = 2.29 * size  # gap-8 next to text-sm
    bullet = size * 0.55
    baseline = center_y + BOLD.cap_height(size) / 2
    bullet_baseline = center_y + BOLD.ink_middle("•") * bullet / BOLD.upem
    bullet_width = BOLD.width("•", bullet)

    parts = []
    x = 0.0
    for item in items:
        label = item.upper()
        parts.append(text_uses(glyphs, BOLD, label, size, x, baseline, tracking))
        x += BOLD.width(label, size, tracking) + gap
        parts.append(f'<g opacity="0.6">{text_uses(glyphs, BOLD, "•", bullet, x, bullet_baseline)}</g>')
        x += bullet_width + gap
    loop = x

    start, length, height = -140.0, 1480.0, 52.0
    copies = math.ceil(length / loop) + 1
    run = f'<g id="{rid}-run" fill="{text}">{"".join(parts)}</g>'
    track = "".join(f'<use href="#{rid}-run" x="{num(start + k * loop)}"/>' for k in range(copies))
    stroke = f' stroke="{border}" stroke-width="1"' if border else ""
    filt = ' filter="url(#band-shadow)"' if shadow else ""
    body = (
        f'<g transform="rotate({num(angle)} 600 {num(center_y)})">'
        f'<rect x="{num(start)}" y="{num(center_y - height / 2)}" width="{num(length)}" height="{num(height)}" fill="{band}"{stroke}{filt}/>'
        f'<g class="{rid}">{track}</g></g>'
    )
    return run, body, loop


def header(theme: str) -> str:
    c = THEMES[theme]
    width, height = 1200, 400
    glyphs = Glyphs()

    # Display name: Philosopher Bold, tracking-tight, centred.
    size, tracking = 104.0, -0.02
    name_width = BOLD.width(NAME, size, tracking)
    if name_width > 980:
        size *= 980 / name_width
        name_width = BOLD.width(NAME, size, tracking)
    name_x = (width - name_width) / 2
    name_baseline = 158.0
    name_d = BOLD.path(NAME, size, name_x, name_baseline, tracking)

    title_size = 30.0
    title_width = REGULAR.width(TITLE, title_size)
    title_baseline = name_baseline + 30 + REGULAR.cap_height(title_size)
    title_d = REGULAR.path(TITLE, title_size, (width - title_width) / 2, title_baseline)

    # linear-gradient(100deg, ...) across the name's box, as CSS draws it.
    top = name_baseline - BOLD.cap_height(size) * 1.05
    box_w, box_h = name_width, name_baseline - top
    cx, cy = name_x + box_w / 2, top + box_h / 2
    rad = math.radians(100)
    dx, dy = math.sin(rad), -math.cos(rad)
    half = (abs(box_w * dx) + abs(box_h * dy)) / 2
    g1, g2, g3 = c["name"]
    name_gradient = (
        f'<linearGradient id="name-gradient" gradientUnits="userSpaceOnUse" '
        f'x1="{num(cx - dx * half)}" y1="{num(cy - dy * half)}" x2="{num(cx + dx * half)}" y2="{num(cy + dy * half)}">'
        f'<stop offset="0" stop-color="{g1}"/><stop offset="0.4" stop-color="{g2}"/><stop offset="1" stop-color="{g3}"/>'
        f'</linearGradient>'
    )

    # Centre lines close together so the bands cross near the middle.
    back_run, back, back_loop = ribbon(glyphs, "ribbon-back", RIBBON_BACK, 322, 3.5,
                                       c["back_band"], None, c["back_text"], shadow=True)
    front_run, front, front_loop = ribbon(glyphs, "ribbon-front", RIBBON_FRONT, 330, -3,
                                          c["front_band"], c["front_border"], c["front_text"], shadow=True)

    style = (
        "<style>"
        f".ribbon-back{{animation:ribbon-back 9s linear infinite reverse}}"
        f".ribbon-front{{animation:ribbon-front 11s linear infinite}}"
        f"@keyframes ribbon-back{{from{{transform:translateX(0px)}}to{{transform:translateX(-{num(back_loop)}px)}}}}"
        f"@keyframes ribbon-front{{from{{transform:translateX(0px)}}to{{transform:translateX(-{num(front_loop)}px)}}}}"
        "@media (prefers-reduced-motion:reduce){.ribbon-back,.ribbon-front{animation:none}}"
        "</style>"
    )
    glow = c["glow_opacity"]
    defs = (
        "<defs>"
        f'<clipPath id="frame"><rect width="{width}" height="{height}" rx="24"/></clipPath>'
        f'<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="600" cy="128" r="360" '
        f'gradientTransform="translate(600 128) scale(1 0.38) translate(-600 -128)">'
        f'<stop offset="0" stop-color="{ROSE}" stop-opacity="{glow}"/>'
        f'<stop offset="0.55" stop-color="{ROSE}" stop-opacity="{num(glow * 0.35, 3)}"/>'
        f'<stop offset="1" stop-color="{ROSE}" stop-opacity="0"/></radialGradient>'
        f"{name_gradient}"
        f'<filter id="band-shadow" x="-5%" y="-80%" width="110%" height="260%">'
        f'<feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="{c["shadow"]}" flood-opacity="{c["shadow_opacity"]}"/></filter>'
        f"{glyphs.render()}{back_run}{front_run}"
        "</defs>"
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-labelledby="title"><title id="title">{NAME}, {TITLE}</title>'
        f"{style}{defs}"
        f'<g clip-path="url(#frame)">'
        f'<rect width="{width}" height="{height}" fill="{c["bg"]}"/>'
        f'<rect width="{width}" height="{height}" fill="url(#glow)"/>'
        f'<path d="{name_d}" fill="url(#name-gradient)"/>'
        f'<path d="{title_d}" fill="{c["title"]}"/>'
        f"{back}{front}</g>"
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="23" fill="none" stroke="{c["frame"]}" stroke-width="2"/>'
        "</svg>\n"
    )


def icon(name: str, x: float, y: float, size: float, color: str) -> str:
    box, paths = ICONS[name]
    return f'<g transform="translate({num(x)} {num(y)}) scale({num(size / box, 4)})" fill="{color}">{paths}</g>'


def button(theme: str, label: str, icon_name: str, primary: bool, icon_after: bool) -> str:
    c = THEMES[theme]
    height, pad, gap, icon_size, size, margin = 40.0, 22.0, 8.0, 16.0, 15.0, 4.0
    text_width = REGULAR.width(label, size)
    pill = text_width + icon_size + gap + 2 * pad
    total = pill + 2 * margin
    fg = c["primary_fg"] if primary else c["secondary_fg"]
    bg = c["primary_bg"] if primary else c["secondary_bg"]
    border = "" if primary else f' stroke="{c["secondary_border"]}" stroke-width="1"'
    baseline = height / 2 + REGULAR.cap_height(size) / 2
    icon_y = (height - icon_size) / 2
    x = margin + pad
    parts = []
    if not icon_after:
        parts.append(icon(icon_name, x, icon_y, icon_size, fg))
        x += icon_size + gap
    parts.append(f'<path d="{REGULAR.path(label, size, x, baseline)}" fill="{fg}"/>')
    if icon_after:
        parts.append(icon(icon_name, x + text_width + gap, icon_y, icon_size, fg))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{num(total)}" height="{num(height)}" '
        f'viewBox="0 0 {num(total)} {num(height)}" role="img" aria-labelledby="title"><title id="title">{label}</title>'
        f'<rect x="{num(margin + 0.5)}" y="0.5" width="{num(pill - 1)}" height="{num(height - 1)}" rx="{num((height - 1) / 2)}" fill="{bg}"{border}/>'
        f'{"".join(parts)}</svg>\n'
    )


def main() -> None:
    for theme in THEMES:
        path = OUT / f"header-{theme}.svg"
        path.write_text(header(theme), encoding="utf-8")
        print(f"{path.relative_to(OUT.parent)}  {path.stat().st_size / 1024:.1f} KB")
        for key, label, icon_name, primary, icon_after in BUTTONS:
            path = OUT / f"button-{key}-{theme}.svg"
            path.write_text(button(theme, label, icon_name, primary, icon_after), encoding="utf-8")
            print(f"{path.relative_to(OUT.parent)}  {path.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
