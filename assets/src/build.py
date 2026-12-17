#!/usr/bin/env python3
"""Build the SVG artwork used by the profile README.

Run from the repository root:

    uv run --with fonttools --with brotli --with uharfbuzz python assets/src/build.py

It writes into assets/:
  header-{dark,light}.svg        animated banner: name, title, sparkles, crossing ribbons
  button-{work,resume,linkedin,email}.svg   colourful call-to-action pills (any theme)
  title-<section>-{dark,light}.svg          section titles with an icon chip and a shimmering rule

All text is drawn as outlines from Philosopher (SIL Open Font License 1.1, see
fonts/OFL.txt), so GitHub shows the same letterforms on every device without
loading a font. Colours follow the elprince.net palette (rose, pink, mint)
widened with Noor AI gold, royal blue and violet.
"""

from __future__ import annotations

import html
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

# key, label, icon, icon after label, gradient, text colour
BUTTONS = [
    ("work", "View my work", "arrow", True, ("#d6336c", "#a8285a"), "#ffffff"),
    ("resume", "Resume", "document", False, ("#00d294", "#00a876"), "#04261b"),
    ("linkedin", "LinkedIn", "linkedin", False, ("#0a66c2", "#004182"), "#ffffff"),
    ("email", "Email", "mail", False, ("#6d4aff", "#4f2fd9"), "#ffffff"),
]

# key, title, icon, gradient start, gradient end
SECTIONS = [
    ("about", "About me", "sparkles", "#e0457b", "#9b5de5"),
    ("projects", "Featured projects", "bolt", "#f5b82e", "#e0457b"),
    ("amazon", "At Amazon", "briefcase", "#ff9900", "#ff5f2e"),
    ("stack", "Tech stack", "code", "#00d294", "#3b82f6"),
    ("certs", "Credentials", "cap", "#f5b82e", "#ff9900"),
    ("analytics", "GitHub analytics", "chart", "#3b82f6", "#9b5de5"),
    ("connect", "Let's connect", "chat", "#e0457b", "#00d294"),
]

# --- Design tokens -------------------------------------------------------------

THEMES = {
    "dark": {
        "canvas": "#0d1117",  # GitHub's dark page, for contrast checks
        "bg": "#000000",
        "frame": "#242424",
        "glow_opacity": 0.30,
        "name": ("#c13b68", "#d4547e", "#f0adc3"),  # .text-gradient-rose
        "title": "#a1a1aa",
        "back_band": "#dc2260",
        "back_text": "#ffffff",
        "front_band": "#141414",
        "front_border": "#242424",
        "front_text": "#a1a1aa",
        "shadow": "#000000",
        "shadow_opacity": 0.7,
        "sparkles": ("#f0adc3", "#00d294", "#f5c542"),
    },
    "light": {
        "canvas": "#ffffff",
        "bg": "#ffffff",
        "frame": "#e5e7eb",
        "glow_opacity": 0.14,
        "name": ("#a83d62", "#c13b68", "#d4547e"),  # deepened so the name stays above 3:1
        "title": "#4b5563",
        "back_band": "#dc2260",
        "back_text": "#ffffff",
        "front_band": "#ffffff",
        "front_border": "#e5e7eb",
        "front_text": "#4b5563",
        "shadow": "#0f172a",
        "shadow_opacity": 0.18,
        "sparkles": ("#d4547e", "#00a876", "#d9a514"),
    },
}
ROSE = "#d4547e"

# x, y, size, colour index, delay, duration
SPARKLES = [
    (148, 64, 11, 0, 0.0, 3.2),
    (1062, 58, 9, 1, 0.8, 2.8),
    (96, 188, 7, 2, 1.6, 3.6),
    (1112, 196, 12, 0, 0.4, 3.0),
    (318, 40, 6, 2, 2.2, 2.6),
    (884, 236, 7, 1, 1.2, 3.4),
    (520, 30, 5, 0, 2.8, 3.0),
    (742, 246, 5, 2, 0.6, 2.4),
    (44, 112, 5, 1, 1.9, 3.1),
    (1166, 118, 6, 2, 2.5, 2.9),
]

# Heroicons v1 solid 20px (MIT), the set elprince.net uses through react-icons,
# and the Simple Icons LinkedIn mark (CC0).
ICONS = {
    "arrow": (20, '<path fill-rule="evenodd" clip-rule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z"/>'),
    "document": (20, '<path fill-rule="evenodd" clip-rule="evenodd" d="M4 4a2 2 0 012-2h4.586A2 2 0 0112 2.586L15.414 6A2 2 0 0116 7.414V16a2 2 0 01-2 2H6a2 2 0 01-2-2V4zm2 6a1 1 0 011-1h6a1 1 0 110 2H7a1 1 0 01-1-1zm1 3a1 1 0 100 2h6a1 1 0 100-2H7z"/>'),
    "mail": (20, '<path d="M2.003 5.884L10 9.882l7.997-3.998A2 2 0 0016 4H4a2 2 0 00-1.997 1.884z"/><path d="M18 8.118l-8 4-8-4V14a2 2 0 002 2h12a2 2 0 002-2V8.118z"/>'),
    "linkedin": (24, '<path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>'),
    "sparkles": (20, '<path fill-rule="evenodd" clip-rule="evenodd" d="M5 2a1 1 0 011 1v1h1a1 1 0 010 2H6v1a1 1 0 01-2 0V6H3a1 1 0 010-2h1V3a1 1 0 011-1zm0 10a1 1 0 011 1v1h1a1 1 0 110 2H6v1a1 1 0 11-2 0v-1H3a1 1 0 110-2h1v-1a1 1 0 011-1zM12 2a1 1 0 01.967.744L14.146 7.2 17.5 9.134a1 1 0 010 1.732l-3.354 1.935-1.18 4.455a1 1 0 01-1.933 0L9.854 12.8 6.5 10.866a1 1 0 010-1.732l3.354-1.935 1.18-4.455A1 1 0 0112 2z"/>'),
    "bolt": (20, '<path fill-rule="evenodd" clip-rule="evenodd" d="M11.3 1.046A1 1 0 0112 2v5h4a1 1 0 01.82 1.573l-7 10A1 1 0 018 18v-5H4a1 1 0 01-.82-1.573l7-10a1 1 0 011.12-.38z"/>'),
    "briefcase": (20, '<path fill-rule="evenodd" clip-rule="evenodd" d="M6 6V5a3 3 0 013-3h2a3 3 0 013 3v1h2a2 2 0 012 2v3.57A22.952 22.952 0 0110 13a22.95 22.95 0 01-8-1.43V8a2 2 0 012-2h2zm2-1a1 1 0 011-1h2a1 1 0 011 1v1H8V5zm1 5a1 1 0 011-1h.01a1 1 0 110 2H10a1 1 0 01-1-1z"/><path d="M2 13.692V16a2 2 0 002 2h12a2 2 0 002-2v-2.308A24.974 24.974 0 0110 15c-2.796 0-5.487-.46-8-1.308z"/>'),
    "code": (20, '<path fill-rule="evenodd" clip-rule="evenodd" d="M12.316 3.051a1 1 0 01.633 1.265l-4 12a1 1 0 11-1.898-.632l4-12a1 1 0 011.265-.633zM5.707 6.293a1 1 0 010 1.414L3.414 10l2.293 2.293a1 1 0 11-1.414 1.414l-3-3a1 1 0 010-1.414l3-3a1 1 0 011.414 0zm8.586 0a1 1 0 011.414 0l3 3a1 1 0 010 1.414l-3 3a1 1 0 11-1.414-1.414L16.586 10l-2.293-2.293a1 1 0 010-1.414z"/>'),
    "cap": (20, '<path d="M10.394 2.08a1 1 0 00-.788 0l-7 3a1 1 0 000 1.84L5.25 8.051a.999.999 0 01.356-.257l4-1.714a1 1 0 11.788 1.838L7.667 9.088l1.94.831a1 1 0 00.787 0l7-3a1 1 0 000-1.838l-7-3zM3.31 9.397L5 10.12v4.102a8.969 8.969 0 00-1.05-.174 1 1 0 01-.89-.89 11.115 11.115 0 01.25-3.762zM9.3 16.573A9.026 9.026 0 007 14.935v-3.957l1.818.78a3 3 0 002.364 0l5.508-2.361a11.026 11.026 0 01.25 3.762 1 1 0 01-.89.89 8.968 8.968 0 00-5.35 2.524 1 1 0 01-1.4 0zM6 18a1 1 0 001-1v-2.065a8.935 8.935 0 00-2-.712V17a1 1 0 001 1z"/>'),
    "chart": (20, '<path d="M2 11a1 1 0 011-1h2a1 1 0 011 1v5a1 1 0 01-1 1H3a1 1 0 01-1-1v-5zM8 7a1 1 0 011-1h2a1 1 0 011 1v9a1 1 0 01-1 1H9a1 1 0 01-1-1V7zM14 4a1 1 0 011-1h2a1 1 0 011 1v12a1 1 0 01-1 1h-2a1 1 0 01-1-1V4z"/>'),
    "chat": (20, '<path d="M2 5a2 2 0 012-2h7a2 2 0 012 2v4a2 2 0 01-2 2H9l-3 3v-3H4a2 2 0 01-2-2V5z"/><path d="M15 7v2a4 4 0 01-4 4H9.828l-1.766 1.767c.28.149.599.233.938.233h2l3 3v-3h2a2 2 0 002-2V9a2 2 0 00-2-2h-1z"/>'),
}


def num(value: float, places: int = 2) -> str:
    text = f"{value:.{places}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return "0" if text in ("", "-0") else text


# --- Colour helpers --------------------------------------------------------------

def rgb(color: str) -> tuple[float, float, float]:
    color = color.lstrip("#")
    return tuple(int(color[i:i + 2], 16) / 255 for i in (0, 2, 4))


def hexcolor(channels) -> str:
    return "#" + "".join(f"{round(min(1, max(0, c)) * 255):02x}" for c in channels)


def mix(a: str, b: str, t: float) -> str:
    return hexcolor(x + (y - x) * t for x, y in zip(rgb(a), rgb(b)))


def luminance(color: str) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb(color))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def readable(color: str, background: str, target: float = 4.5) -> str:
    """Tint toward white on dark grounds, or shade toward black on light ones, until it reads."""
    toward = "#ffffff" if luminance(background) < 0.5 else "#000000"
    for step in range(21):
        candidate = mix(color, toward, step / 20)
        if contrast(candidate, background) >= target:
            return candidate
    return toward


# --- Type ---------------------------------------------------------------------------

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


def icon(name: str, x: float, y: float, size: float, color: str) -> str:
    box, paths = ICONS[name]
    return f'<g transform="translate({num(x)} {num(y)}) scale({num(size / box, 4)})" fill="{color}">{paths}</g>'


def sparkle_path(cx: float, cy: float, r: float) -> str:
    """A four-pointed star with concave sides."""
    k = r * 0.18
    return (
        f"M{num(cx)} {num(cy - r)}C{num(cx + k)} {num(cy - k)} {num(cx + k)} {num(cy - k)} {num(cx + r)} {num(cy)}"
        f"C{num(cx + k)} {num(cy + k)} {num(cx + k)} {num(cy + k)} {num(cx)} {num(cy + r)}"
        f"C{num(cx - k)} {num(cy + k)} {num(cx - k)} {num(cy + k)} {num(cx - r)} {num(cy)}"
        f"C{num(cx - k)} {num(cy - k)} {num(cx - k)} {num(cy - k)} {num(cx)} {num(cy - r)}Z"
    )


# --- Header -------------------------------------------------------------------------

def ribbon(glyphs: Glyphs, rid: str, items: list[str], center_y: float, angle: float,
           band: str, border: str | None, text: str) -> tuple[str, str, float]:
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
    body = (
        f'<g transform="rotate({num(angle)} 600 {num(center_y)})">'
        f'<rect x="{num(start)}" y="{num(center_y - height / 2)}" width="{num(length)}" height="{num(height)}" fill="{band}"{stroke} filter="url(#band-shadow)"/>'
        f'<g class="{rid}">{track}</g></g>'
    )
    return run, body, loop


def header(theme: str) -> str:
    c = THEMES[theme]
    width, height = 1200, 400
    glyphs = Glyphs()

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

    back_run, back, back_loop = ribbon(glyphs, "ribbon-back", RIBBON_BACK, 322, 3.5,
                                       c["back_band"], None, c["back_text"])
    front_run, front, front_loop = ribbon(glyphs, "ribbon-front", RIBBON_FRONT, 330, -3,
                                          c["front_band"], c["front_border"], c["front_text"])

    sparkles = "".join(
        f'<path class="sp" d="{sparkle_path(x, y, r)}" fill="{c["sparkles"][i]}" '
        f'style="animation-delay:{num(delay)}s;animation-duration:{num(duration)}s"/>'
        for x, y, r, i, delay, duration in SPARKLES
    )

    style = (
        "<style>"
        ".ribbon-back{animation:ribbon-back 9s linear infinite reverse}"
        ".ribbon-front{animation:ribbon-front 11s linear infinite}"
        f"@keyframes ribbon-back{{from{{transform:translateX(0px)}}to{{transform:translateX(-{num(back_loop)}px)}}}}"
        f"@keyframes ribbon-front{{from{{transform:translateX(0px)}}to{{transform:translateX(-{num(front_loop)}px)}}}}"
        ".sp{transform-box:fill-box;transform-origin:center;animation:twinkle 3s ease-in-out infinite}"
        "@keyframes twinkle{0%,100%{opacity:.2;transform:scale(.55) rotate(0deg)}50%{opacity:1;transform:scale(1) rotate(45deg)}}"
        "@media (prefers-reduced-motion:reduce){.ribbon-back,.ribbon-front,.sp{animation:none}.sp{opacity:.8}}"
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
        f"{sparkles}"
        f'<path d="{name_d}" fill="url(#name-gradient)"/>'
        f'<path d="{title_d}" fill="{c["title"]}"/>'
        f"{back}{front}</g>"
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="23" fill="none" stroke="{c["frame"]}" stroke-width="2"/>'
        "</svg>\n"
    )


# --- Buttons ------------------------------------------------------------------------

def button(label: str, icon_name: str, icon_after: bool, colors: tuple[str, str], fg: str) -> str:
    """A glossy pill with its own colour, so it reads on GitHub's light and dark pages."""
    pill_h, pad, gap, icon_size, size = 44.0, 24.0, 10.0, 18.0, 16.0
    left, right, top, bottom = 8.0, 8.0, 4.0, 14.0
    text_width = BOLD.width(label, size)
    pill_w = text_width + icon_size + gap + 2 * pad
    width, height = pill_w + left + right, pill_h + top + bottom
    c1, c2 = colors
    baseline = top + pill_h / 2 + BOLD.cap_height(size) / 2
    icon_y = top + (pill_h - icon_size) / 2
    x = left + pad
    parts = []
    if not icon_after:
        parts.append(icon(icon_name, x, icon_y, icon_size, fg))
        x += icon_size + gap
    parts.append(f'<path d="{BOLD.path(label, size, x, baseline)}" fill="{fg}"/>')
    if icon_after:
        parts.append(icon(icon_name, x + text_width + gap, icon_y, icon_size, fg))
    r = pill_h / 2
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{num(width)}" height="{num(height)}" '
        f'viewBox="0 0 {num(width)} {num(height)}" role="img" aria-labelledby="title"><title id="title">{html.escape(label)}</title>'
        "<defs>"
        f'<linearGradient id="fill" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
        '<linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.28"/>'
        '<stop offset="0.5" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
        f'<filter id="glow" x="-20%" y="-30%" width="140%" height="190%"><feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="{c1}" flood-opacity="0.45"/></filter>'
        "</defs>"
        f'<rect x="{num(left)}" y="{num(top)}" width="{num(pill_w)}" height="{num(pill_h)}" rx="{num(r)}" fill="url(#fill)" filter="url(#glow)"/>'
        f'<rect x="{num(left)}" y="{num(top)}" width="{num(pill_w)}" height="{num(pill_h)}" rx="{num(r)}" fill="url(#gloss)"/>'
        f'<rect x="{num(left + 0.5)}" y="{num(top + 0.5)}" width="{num(pill_w - 1)}" height="{num(pill_h - 1)}" rx="{num(r - 0.5)}" fill="none" stroke="#ffffff" stroke-opacity="0.18"/>'
        f'{"".join(parts)}</svg>\n'
    )


# --- Section titles -------------------------------------------------------------------

def section_title(theme: str, label: str, icon_name: str, c1: str, c2: str) -> str:
    """Icon chip, gradient title and a shimmering rule.

    The image is only as wide as its content, so GitHub shows it at full size on
    desktop and shrinks it as little as possible on phones.
    """
    canvas = THEMES[theme]["canvas"]
    height = 72.0
    chip, chip_x, chip_y = 46.0, 2.0, 13.0
    size = 30.0
    text_x = chip_x + chip + 16
    middle = chip_y + chip / 2
    baseline = middle + BOLD.cap_height(size) / 2
    text_w = BOLD.width(label, size)
    t1, t2 = readable(mix(c1, "#ffffff", 0.25) if theme == "dark" else c1, canvas), readable(
        mix(c2, "#ffffff", 0.25) if theme == "dark" else c2, canvas)
    line_x = text_x + text_w + 20
    line_w = 120.0
    width = line_x + line_w + 2
    # White icons unless the chip is too light for them.
    glyph = "#ffffff" if contrast("#ffffff", mix(c1, c2, 0.5)) >= 2.2 else "#1f1300"
    icon_size = 24.0
    shine_w = 60.0
    travel = line_w + shine_w
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{num(width)}" height="{num(height)}" viewBox="0 0 {num(width)} {num(height)}" '
        f'role="img" aria-labelledby="title"><title id="title">{html.escape(label)}</title>'
        "<style>"
        f".shine{{animation:shine 4.2s cubic-bezier(.4,0,.2,1) infinite}}"
        f"@keyframes shine{{0%{{transform:translateX(-{num(shine_w)}px)}}70%,100%{{transform:translateX({num(travel)}px)}}}}"
        "@media (prefers-reduced-motion:reduce){.shine{animation:none;opacity:0}}"
        "</style>"
        "<defs>"
        f'<linearGradient id="chip" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
        '<linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.32"/>'
        '<stop offset="0.55" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="text" gradientUnits="userSpaceOnUse" x1="{num(text_x)}" y1="0" x2="{num(text_x + text_w)}" y2="0">'
        f'<stop offset="0" stop-color="{t1}"/><stop offset="1" stop-color="{t2}"/></linearGradient>'
        f'<linearGradient id="rule" gradientUnits="userSpaceOnUse" x1="{num(line_x)}" y1="0" x2="{num(width)}" y2="0">'
        f'<stop offset="0" stop-color="{c2}" stop-opacity="0.95"/><stop offset="0.5" stop-color="{c1}" stop-opacity="0.5"/>'
        f'<stop offset="1" stop-color="{c1}" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity="0"/>'
        '<stop offset="0.5" stop-color="#ffffff" stop-opacity="0.95"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
        f'<clipPath id="rule-clip"><rect x="{num(line_x)}" y="{num(middle - 1.5)}" width="{num(line_w)}" height="3" rx="1.5"/></clipPath>'
        f'<filter id="glow" x="-40%" y="-40%" width="180%" height="190%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="{c1}" flood-opacity="0.5"/></filter>'
        "</defs>"
        f'<rect x="{num(chip_x)}" y="{num(chip_y)}" width="{num(chip)}" height="{num(chip)}" rx="13" fill="url(#chip)" filter="url(#glow)"/>'
        f'<rect x="{num(chip_x)}" y="{num(chip_y)}" width="{num(chip)}" height="{num(chip)}" rx="13" fill="url(#gloss)"/>'
        f'{icon(icon_name, chip_x + (chip - icon_size) / 2, chip_y + (chip - icon_size) / 2, icon_size, glyph)}'
        f'<path d="{BOLD.path(label, size, text_x, baseline)}" fill="url(#text)"/>'
        f'<rect x="{num(line_x)}" y="{num(middle - 1.5)}" width="{num(line_w)}" height="3" rx="1.5" fill="url(#rule)"/>'
        f'<g clip-path="url(#rule-clip)"><rect class="shine" x="{num(line_x)}" y="{num(middle - 1.5)}" width="{num(shine_w)}" height="3" fill="url(#sheen)"/></g>'
        "</svg>\n"
    )


def write(name: str, svg: str) -> None:
    path = OUT / name
    path.write_text(svg, encoding="utf-8")
    print(f"assets/{name}  {path.stat().st_size / 1024:.1f} KB")


def main() -> None:
    for theme in THEMES:
        write(f"header-{theme}.svg", header(theme))
        for key, label, icon_name, c1, c2 in SECTIONS:
            write(f"title-{key}-{theme}.svg", section_title(theme, label, icon_name, c1, c2))
    for key, label, icon_name, icon_after, colors, fg in BUTTONS:
        write(f"button-{key}.svg", button(label, icon_name, icon_after, colors, fg))


if __name__ == "__main__":
    main()
