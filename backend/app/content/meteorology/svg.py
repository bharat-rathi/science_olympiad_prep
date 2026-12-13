"""Dependency-free SVG helpers for the Meteorology infographics and badges.

The drawing primitives (text, rect, circle, line, path, card ...) are shared
with the Solar System pack; this module adds a weather palette, a sky-style
canvas, and the flashcard badge. Everything is pure string building, so the
same code always produces byte-identical SVG that the seed stores as data
URLs -- no image service and no LLM call.
"""

from app.content.solar_system.svg import (  # noqa: F401  (re-exported for the pack)
    BLUE,
    FONT,
    GOLD,
    GREEN,
    ICE,
    MUTED,
    PANEL,
    PANEL_EDGE,
    PURPLE,
    RED,
    TEXT,
    card,
    circle,
    data_url,
    esc,
    line,
    mtext,
    para,
    path,
    rect,
    text,
    wrap,
)

BG = "#0c1a2e"  # deep night-sky blue; reads well in light and dark themes
SKY = "#1c3a5e"
WARM = "#ff8a4c"
COLD = "#5fb4ff"
CLOUD = "#dbe7f5"
RAIN = "#4da3ff"
STORM = "#7d6bd6"
LEAF = "#6fdc8c"

SOURCE = "Sources: NOAA / National Weather Service, NASA; topics follow the 2027 Div. B Meteorology rules"


def canvas(width: int, height: int, title: str, subtitle: str, body: str, source: str = SOURCE) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        'shape-rendering="geometricPrecision" text-rendering="geometricPrecision">'
        '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTED}"/></marker>'
        f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{BG}"/><stop offset="100%" stop-color="{SKY}"/></linearGradient>'
        "</defs>"
        f'<rect width="{width}" height="{height}" fill="url(#sky)"/>'
        + text(32, 48, title, 30, GOLD, "bold")
        + text(32, 76, subtitle, 16, MUTED)
        + body
        + text(width - 20, height - 14, source, 11, MUTED, anchor="end")
        + "</svg>"
    )


def badge_svg(label: str, sub: str, color: str) -> str:
    """Square flashcard badge, designed to survive the front-of-card circle
    crop (the student page renders it at 96px with border-radius 50%)."""
    size = 240
    big = 54 if len(label) <= 4 else 42 if len(label) <= 6 else 32 if len(label) <= 9 else 26
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
        f'<defs><radialGradient id="g" cx="35%" cy="30%" r="80%"><stop offset="0%" stop-color="#ffffff" stop-opacity="0.35"/>'
        f'<stop offset="45%" stop-color="{color}"/><stop offset="100%" stop-color="{BG}"/></radialGradient></defs>'
        f'<rect width="{size}" height="{size}" fill="{BG}"/>'
        + circle(120, 120, 112, "url(#g)")
        + circle(120, 120, 112, "none", stroke="#ffffff", stroke_width=3, opacity=0.35)
        + f'<path d="M 28 150 C 70 120, 170 180, 212 150" fill="none" stroke="{CLOUD}" stroke-width="2" opacity="0.3"/>'
        + text(120, 120 + big * 0.35, label, big, "#ffffff", "bold", "middle")
        + text(120, 178, sub, 17, "#ffffff", "bold", "middle")
        + "</svg>"
    )
