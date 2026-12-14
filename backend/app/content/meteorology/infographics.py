"""Infographics for the Meteorology learning chapters.

Each function returns a complete SVG document built from plain strings, so
the output is deterministic. `INFOGRAPHICS` maps a stable key to
(caption, builder); the seed stores each rendered SVG as a Diagram data URL
on the chapter that lists that key. Numbers are rounded standard values
(NOAA / National Weather Service, NASA); the worked numbers match the
lesson text.
"""

import math
from collections.abc import Callable

from app.content.meteorology.svg import (
    BLUE,
    CLOUD,
    COLD,
    GOLD,
    GREEN,
    ICE,
    LEAF,
    MUTED,
    PANEL,
    PANEL_EDGE,
    PURPLE,
    RAIN,
    RED,
    TEXT,
    WARM,
    canvas,
    card,
    circle,
    line,
    para,
    path,
    rect,
    text,
)

# ------------------------------------------------------------ atmosphere layers


def atmosphere_layers() -> str:
    w, h = 1060, 640
    body = ""
    layers = [
        ("Thermosphere", "above ~85 km", "Very thin air; the aurora and the space station are here. Temperature climbs to hundreds of degrees.", "#a25bd6"),
        ("Mesosphere", "~50 to 85 km", "Coldest layer (about -90 C at the top). Meteors burn up here.", "#4d7fd6"),
        ("Stratosphere", "~12 to 50 km", "The ozone layer absorbs UV, so it WARMS with height: very stable. Anvils flatten against its floor.", "#3fa7b8"),
        ("Troposphere", "0 to ~12 km", "All the weather and nearly all the water vapor. Temperature falls ~6.5 C per km.", "#4aa66a"),
    ]
    heights = [120, 110, 120, 130]
    y = 560
    for (name, rng, note, color), band in zip(layers[::-1], heights[::-1], strict=True):
        y -= band
        body += rect(40, y, 440, band, fill=color, stroke=PANEL_EDGE, rx=6, opacity=0.9)
        body += text(56, y + 28, name, 19, "#ffffff", "bold")
        body += text(56, y + 50, rng, 14, "#ffffff")
        body += para(56, y + 72, note, 58, 13, "#ffffff")
    # Tropopause marker.
    body += line(40, 560 - 130, 480, 560 - 130, GOLD, 2, "6 4")
    body += text(470, 560 - 136, "TROPOPAUSE", 14, GOLD, "bold", "end")
    body += para(470, 560 - 108, "~16-18 km in the tropics, ~8-9 km at the poles", 30, 13, "#ffffff", anchor="end")
    # Temperature profile (schematic).
    x0, x1 = 600, 1020
    body += rect(x0 - 20, 90, x1 - x0 + 40, 470, fill=PANEL, stroke=PANEL_EDGE)
    body += text(x0, 118, "Temperature profile (not to scale)", 15, MUTED)

    def tx(t: float) -> float:
        return x0 + (t + 100) * 1.45

    pts = [(15, 560), (-55, 430), (-55, 420), (-2, 310), (-90, 200), (-90, 190), (35, 140)]
    d = "M " + " L ".join(f"{tx(t):.0f} {yy}" for t, yy in pts)
    body += path(d, WARM, 4)
    for t, label, yy in [(15, "15 C at the ground", 556), (-55, "-55 C", 436), (-2, "~0 C", 316), (-90, "-90 C", 206)]:
        body += circle(tx(t), yy - (4 if t == 15 else 0), 5, WARM)
        body += text(tx(t) + (12 if t != -90 else 12), yy + 4, label, 13, TEXT)
    body += text(tx(35) - 8, 136, "hundreds of C", 13, TEXT, anchor="end")
    body += line(x0, 575, x1, 575, MUTED, 1.5)
    body += text(x0, 595, "colder", 13, MUTED)
    body += text(x1, 595, "hotter", 13, MUTED, anchor="end")
    return canvas(w, h, "Layers of the atmosphere", "Weather lives in the lowest layer; the tropopause is the lid.", body)


# ------------------------------------------------------------ latent heat


def latent_heat() -> str:
    w, h = 1060, 600
    body = ""
    boxes = [(110, "ICE", ICE), (470, "LIQUID WATER", RAIN), (830, "WATER VAPOR", CLOUD)]
    for cx, label, color in boxes:
        body += rect(cx - 80, 250, 160, 90, fill=PANEL, stroke=color, stroke_width=3)
        body += text(cx, 302, label, 18, color, "bold", "middle")

    def pair(x_from: float, x_to: float, top: str, bottom: str, top_note: str, bottom_note: str) -> str:
        s = ""
        s += line(x_from + 85, 270, x_to - 85, 270, RED, 3, arrow=True)
        s += text((x_from + x_to) / 2, 244, top, 15, RED, "bold", "middle")
        s += text((x_from + x_to) / 2, 227, top_note, 13, MUTED, anchor="middle")
        s += line(x_to - 85, 322, x_from + 85, 322, WARM, 3, arrow=True)
        s += text((x_from + x_to) / 2, 350, bottom, 15, WARM, "bold", "middle")
        s += text((x_from + x_to) / 2, 369, bottom_note, 13, MUTED, anchor="middle")
        return s

    body += pair(110, 470, "MELTING", "FREEZING", "absorbs 3.34 x 10^5 J/kg", "releases 3.34 x 10^5 J/kg")
    body += pair(470, 830, "EVAPORATION", "CONDENSATION", "absorbs 2.5 x 10^6 J/kg", "releases 2.5 x 10^6 J/kg")
    # Sublimation over the top, deposition underneath.
    body += path("M 110 245 C 110 120, 830 120, 830 245", RED, 3, arrow=True)
    body += text(470, 150, "SUBLIMATION: absorbs ~2.83 x 10^6 J/kg (melt + evaporate)", 15, RED, "bold", "middle")
    body += path("M 830 345 C 830 480, 110 480, 110 345", WARM, 3, arrow=True)
    body += text(470, 470, "DEPOSITION (frost): releases ~2.83 x 10^6 J/kg", 15, WARM, "bold", "middle")
    body += rect(60, 500, 940, 72, fill=PANEL, stroke=PANEL_EDGE)
    body += text(80, 530, "Toward vapor = the air LOSES heat (cooling).  Toward ice = the air GAINS heat (warming).", 16, TEXT, "bold")
    body += text(80, 556, "Condensation's 2.5 x 10^6 J/kg is the fuel of thunderstorms and hurricanes.", 15, GOLD)
    return canvas(w, h, "Latent heat: the hidden heat of phase changes", "Energy moves with every change of state -- with no change in temperature.", body)


# ------------------------------------------------------------ humidity capacity


def humidity_capacity() -> str:
    w, h = 1060, 680
    cap = [(0, 3.8), (10, 7.7), (20, 14.9), (30, 27.6)]
    actual = 7.0
    x0, y0, cw, ch = 90, 120, 620, 420
    body = rect(x0 - 70, y0 - 30, cw + 100, ch + 120, fill=PANEL, stroke=PANEL_EDGE)
    scale = ch / 30.0
    for g in range(0, 31, 5):
        yy = y0 + ch - g * scale
        body += line(x0, yy, x0 + cw, yy, PANEL_EDGE, 1)
        body += text(x0 - 10, yy + 5, str(g), 13, MUTED, anchor="end")
    body += text(x0 - 56, y0 - 10, "g of vapor per kg of air", 13, MUTED)
    bw = 90
    for i, (t, c) in enumerate(cap):
        bx = x0 + 40 + i * 150
        bh = c * scale
        body += rect(bx, y0 + ch - bh, bw, bh, fill=COLD, stroke=COLD, rx=4, opacity=0.55)
        body += text(bx + bw / 2, y0 + ch - bh - 8, f"{c}", 15, TEXT, "bold", "middle")
        body += text(bx + bw / 2, y0 + ch + 24, f"{t} C", 15, TEXT, "bold", "middle")
        shown = min(actual, c)
        body += rect(bx + 20, y0 + ch - shown * scale, bw - 40, shown * scale, fill=GREEN, stroke=GREEN, rx=3, opacity=0.9)
    yy = y0 + ch - actual * scale
    body += line(x0, yy, x0 + cw, yy, GREEN, 2, "7 5")
    body += text(x0 + cw - 4, yy - 8, "the air actually holds 7.0 g/kg", 14, GREEN, "bold", "end")
    body += text(x0 - 56, y0 + ch + 56, "Blue bar = the most the air COULD hold (saturation) at that temperature", 13, MUTED)
    # Right-hand readout.
    rx = 760
    body += text(rx, 150, "Same 7.0 g/kg of vapor...", 17, GREEN, "bold")
    rows = [
        ("30 C", "RH = 7.0 / 27.6 = 25%", "dry feeling"),
        ("20 C", "RH = 7.0 / 14.9 = 47%", ""),
        ("10 C", "RH = 7.0 / 7.7 = 91%", "almost saturated"),
        ("8.5 C", "RH = 100%", "= the DEW POINT"),
        ("0 C", "RH = 100%", "3.2 g/kg condenses: dew, fog or cloud"),
    ]
    for i, (t, a, b) in enumerate(rows):
        yy2 = 190 + i * 62
        body += rect(rx, yy2, 280, 52, fill=PANEL, stroke=PANEL_EDGE, rx=8)
        body += text(rx + 12, yy2 + 22, f"{t}:  {a}", 14, TEXT, "bold")
        if b:
            body += text(rx + 12, yy2 + 42, b, 13, GOLD)
    body += para(rx, 530, "Cool the air and its capacity shrinks -- the vapor didn't change, so RH climbs. The dew point stays 8.5 C all the way.", 34, 13, MUTED)
    return canvas(w, h, "Relative humidity and the dew point", "Warm air can hold much more vapor: capacity roughly doubles every 10 C.", body)


# ------------------------------------------------------------ pressure with height


def pressure_height() -> str:
    w, h = 1060, 620
    x0, y0, cw, ch = 110, 110, 560, 420
    body = rect(x0 - 30, y0 - 30, cw + 60, ch + 80, fill=PANEL, stroke=PANEL_EDGE)

    def px(p: float) -> float:
        return x0 + p / 1013.0 * cw

    def py(z: float) -> float:
        return y0 + ch - z / 17.0 * ch

    for z in (0, 5.5, 11, 16.5):
        body += line(x0, py(z), x0 + cw, py(z), PANEL_EDGE, 1)
        body += text(x0 - 8, py(z) + 5, f"{z:g} km", 13, MUTED, anchor="end")
    for p in (0, 250, 500, 750, 1000):
        body += line(px(p), y0, px(p), y0 + ch, PANEL_EDGE, 1)
        body += text(px(p), y0 + ch + 22, str(p), 13, MUTED, anchor="middle")
    body += text(x0 + cw / 2, y0 + ch + 44, "pressure (hPa = mb)", 14, MUTED, anchor="middle")
    pts = [(1013.25 * 2 ** (-z / 5.5), z) for z in [i * 0.25 for i in range(0, 69)]]
    body += path("M " + " L ".join(f"{px(p):.1f} {py(z):.1f}" for p, z in pts), GOLD, 4)
    for z, label in [(0, "1013 hPa at sea level"), (5.5, "~507 hPa: half the air is below"), (11, "~253 hPa (jet-stream height)"), (16.5, "~127 hPa")]:
        p = 1013.25 * 2 ** (-z / 5.5)
        body += circle(px(p), py(z), 6, WARM)
        if z == 0:
            body += text(px(p) - 12, py(z) - 12, label, 13, TEXT, anchor="end")
        else:
            body += text(px(p) + 14, py(z) + 5, label, 13, TEXT)
    # Everest.
    pe = 1013.25 * 2 ** (-8.85 / 5.5)
    body += circle(px(pe), py(8.85), 6, RED)
    body += text(px(pe) + 14, py(8.85) + 5, f"Mt. Everest 8.85 km: ~{pe:.0f} hPa", 13, RED, "bold")
    rx = 730
    body += card(rx, 110, 300, 150, "The halving rule", "Pressure drops by about HALF for every 5.5 km you climb: p = 1013 x 2^(-z / 5.5 km).", GOLD, body_size=14)
    body += card(rx, 280, 300, 130, "Near the ground", "About 1 hPa per 8 m (about 1 inHg per 1,000 ft). A pilot's altimeter is an aneroid barometer.", COLD, body_size=14)
    body += card(rx, 430, 300, 110, "Why 500 hPa matters", "The 500 hPa chart sits near 5.5 km -- the 'middle of the atmosphere' that forecasters watch.", LEAF, body_size=14)
    return canvas(w, h, "Pressure falls with height", "Roughly exponentially: about half is gone every 5.5 km.", body)


# ------------------------------------------------------------ four lifting mechanisms


def lifting_mechanisms() -> str:
    w, h = 1060, 640
    body = ""
    pw, ph = 490, 240
    panels = [(30, 100, "1. Convection"), (540, 100, "2. Orographic"), (30, 370, "3. Frontal"), (540, 370, "4. Convergence")]
    for x, y, title in panels:
        body += rect(x, y, pw, ph, fill=PANEL, stroke=PANEL_EDGE)
        body += text(x + 14, y + 26, title, 18, GOLD, "bold")
    # 1. Convection: sun + ground + rising bubbles.
    x, y = 30, 100
    body += rect(x + 10, y + ph - 40, pw - 20, 30, fill="#8a6a45", stroke="none", rx=4)
    body += circle(x + 420, y + 60, 24, "#ffd166")
    for i in range(3):
        bx = x + 110 + i * 120
        body += path(f"M {bx} {y + ph - 50} C {bx - 14} {y + 150}, {bx + 14} {y + 110}, {bx} {y + 70}", WARM, 3, arrow=True)
    body += circle(x + 230, y + 70, 28, CLOUD, opacity=0.9)
    body += circle(x + 262, y + 82, 22, CLOUD, opacity=0.9)
    body += text(x + 180, y + 26, "Sun-heated ground warms the air", 13, MUTED)
    # 2. Orographic: mountain.
    x, y = 540, 100
    body += f'<polygon points="{x + 150},{y + ph - 10} {x + 290},{y + 80} {x + 440},{y + ph - 10}" fill="#6b7a8f" stroke="{PANEL_EDGE}"/>'
    body += path(f"M {x + 20} {y + 190} C {x + 120} {y + 190}, {x + 170} {y + 120}, {x + 280} {y + 62}", COLD, 4, arrow=True)
    body += circle(x + 270, y + 55, 22, CLOUD, opacity=0.9)
    body += circle(x + 300, y + 62, 18, CLOUD, opacity=0.9)
    body += text(x + 40, y + 70, "wind", 14, COLD, "bold")
    body += text(x + 180, y + 26, "Windward side wet; lee side dry", 13, MUTED)
    # 3. Frontal: cold wedge.
    x, y = 30, 370
    body += f'<polygon points="{x + 10},{y + ph - 10} {x + 480},{y + ph - 10} {x + 480},{y + 130} {x + 330},{y + 130} {x + 200},{y + ph - 10}" fill="{COLD}" opacity="0.55"/>'
    body += path(f"M {x + 90} {y + 120} C {x + 220} {y + 120}, {x + 300} {y + 90}, {x + 420} {y + 60}", WARM, 4, arrow=True)
    body += text(x + 230, y + 210, "cold, dense air wedge", 14, TEXT, "bold")
    body += text(x + 60, y + 108, "warm air is forced up", 14, WARM, "bold")
    # 4. Convergence.
    x, y = 540, 370
    body += line(x + 40, y + 190, x + 220, y + 190, COLD, 4, arrow=True)
    body += line(x + 450, y + 190, x + 270, y + 190, COLD, 4, arrow=True)
    body += path(f"M {x + 245} {y + 190} L {x + 245} {y + 70}", WARM, 4, arrow=True)
    body += text(x + 262, y + 110, "up", 15, WARM, "bold")
    body += text(x + 180, y + 26, "Air squeezed together must rise", 13, MUTED)
    body += text(x + 14, y + 226, "e.g. sea breezes and the center of a low", 13, MUTED)
    return canvas(w, h, "Four ways to lift air", "Rising air cools, and cooling air makes clouds: no lift, no storm.", body)


# ------------------------------------------------------------ highs and lows


def highs_lows() -> str:
    w, h = 1060, 600
    body = ""

    def spiral(cx: float, cy: float, clockwise: bool, inward: bool, color: str) -> str:
        s = ""
        r_out, r_in = 130, 55
        for k in range(6):
            a0 = math.radians(k * 60)
            sweep = math.radians(70) * (1 if clockwise else -1)
            pts = []
            for i in range(0, 9):
                f = i / 8
                a = a0 + sweep * f
                r = (r_out + (r_in - r_out) * f) if inward else (r_in + (r_out - r_in) * f)
                pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
            s += path("M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts), color, 3, arrow=True)
        return s

    # Low: counterclockwise and inward (northern hemisphere).
    body += rect(30, 100, 490, 420, fill=PANEL, stroke=PANEL_EDGE)
    body += spiral(275, 320, False, True, COLD)
    body += circle(275, 320, 30, RED, opacity=0.85)
    body += text(275, 328, "L", 26, "#ffffff", "bold", "middle")
    body += text(54, 134, "LOW (cyclone)", 20, COLD, "bold")
    body += text(54, 158, "counterclockwise, spiraling IN", 14, TEXT)
    body += text(54, 490, "Air converges, rises, cools: clouds and storms", 14, GOLD, "bold")
    body += text(54, 510, "Rising air aloft diverges to keep it going.", 13, MUTED)
    # High: clockwise and outward.
    body += rect(540, 100, 490, 420, fill=PANEL, stroke=PANEL_EDGE)
    body += spiral(785, 320, True, False, WARM)
    body += circle(785, 320, 30, BLUE, opacity=0.85)
    body += text(785, 328, "H", 26, "#ffffff", "bold", "middle")
    body += text(564, 134, "HIGH (anticyclone)", 20, WARM, "bold")
    body += text(564, 158, "clockwise, spiraling OUT", 14, TEXT)
    body += text(564, 490, "Air sinks and warms: clear, calm, dry", 14, GOLD, "bold")
    body += text(564, 510, "Sinking air makes inversions and haze.", 13, MUTED)
    body += text(530, 566, "Northern Hemisphere shown. In the Southern Hemisphere both directions reverse.", 15, MUTED, anchor="middle")
    return canvas(w, h, "Winds around highs and lows", "Friction makes surface winds cross the isobars toward low pressure.", body)


# ------------------------------------------------------------ three-cell circulation


def three_cell() -> str:
    w, h = 1060, 640

    def lx(lat: float) -> float:
        return 90 + lat * 9.4

    gy, ty = 470, 170  # ground line, tropopause line
    body = ""
    body += rect(60, 130, 920, 400, fill=PANEL, stroke=PANEL_EDGE)
    body += line(90, ty, 940, ty, GOLD, 2, "6 4")
    body += text(100, ty - 8, "tropopause (the lid)", 13, GOLD)
    body += line(90, gy, 940, gy, "#6b7a8f", 6)
    cells = [
        (0, 30, "HADLEY CELL", WARM, "left", "rises at the equator, sinks near 30"),
        (30, 60, "FERREL CELL", LEAF, "right", "driven by the other two"),
        (60, 90, "POLAR CELL", COLD, "left", "cold air sinks at the pole"),
    ]
    for a, b, name, color, surf, note in cells:
        xa, xb = lx(a), lx(b)
        mid = (xa + xb) / 2
        # Aloft arrow direction: opposite to the surface flow.
        if surf == "left":
            body += line(xa + 20, ty + 45, xb - 20, ty + 45, color, 4, arrow=True)  # aloft: toward higher latitude
            body += line(xb - 20, gy - 30, xa + 20, gy - 30, color, 4, arrow=True)  # surface: toward lower latitude
        else:
            body += line(xb - 20, ty + 45, xa + 20, ty + 45, color, 4, arrow=True)
            body += line(xa + 20, gy - 30, xb - 20, gy - 30, color, 4, arrow=True)
        body += text(mid, 255, name, 18, color, "bold", "middle")
        body += text(mid, 278, note, 13, MUTED, anchor="middle")
    for lat, kind, color in [(0, "L", RED), (30, "H", BLUE), (60, "L", RED), (90, "H", BLUE)]:
        x = lx(lat) if lat < 90 else lx(90) - 14
        body += circle(x, 505, 15, color)
        body += text(x, 511, kind, 16, "#ffffff", "bold", "middle")
    for lat in (0, 30, 60, 90):
        x = lx(lat) if lat < 90 else lx(90) - 14
        body += text(x, 560, f"{lat} deg", 14, TEXT, "bold", "middle")
    body += text(lx(15), 416, "NE trade winds", 15, WARM, "bold", "middle")
    body += text(lx(45), 416, "Westerlies (SW)", 15, LEAF, "bold", "middle")
    body += text(lx(75), 416, "Polar easterlies", 15, COLD, "bold", "middle")
    for lat, up in [(0, True), (30, False), (60, True), (90, False)]:
        x = lx(lat) if lat < 90 else lx(90) - 14
        a, b = (gy - 40, ty + 60) if up else (ty + 60, gy - 40)
        body += line(x, a, x, b, TEXT, 3, arrow=True)
    body += text(lx(0) + 16, 335, "ITCZ: rising, rainy", 14, TEXT)
    body += text(lx(30) - 14, 335, "sinking: deserts", 14, TEXT, anchor="end")
    body += text(lx(60) + 14, 335, "polar front: storms", 14, TEXT)
    body += text(lx(90) - 28, 335, "sinking: dry cold", 14, TEXT, anchor="end")
    body += text(60, 598, "Northern Hemisphere cross-section, equator (left) to North Pole (right). Surface winds are the arrows at the bottom of each cell.", 14, MUTED)
    return canvas(w, h, "Global circulation: three cells", "Pressure belts: low at 0 and 60 degrees, high at 30 degrees and the poles.", body)


# ------------------------------------------------------------ lapse rates / parcel


def lapse_rates() -> str:
    w, h = 1060, 660
    x0, y0, cw, ch = 110, 110, 560, 460
    tmin, tmax, zmax = -20, 34, 6.0

    def px(t: float) -> float:
        return x0 + (t - tmin) / (tmax - tmin) * cw

    def py(z: float) -> float:
        return y0 + ch - z / zmax * ch

    body = rect(x0 - 40, y0 - 30, cw + 70, ch + 90, fill=PANEL, stroke=PANEL_EDGE)
    for z in range(0, 7):
        body += line(x0, py(z), x0 + cw, py(z), PANEL_EDGE, 1)
        body += text(x0 - 8, py(z) + 5, f"{z} km", 13, MUTED, anchor="end")
    for t in range(-20, 35, 10):
        body += line(px(t), y0, px(t), y0 + ch, PANEL_EDGE, 1)
        body += text(px(t), y0 + ch + 22, f"{t} C", 13, MUTED, anchor="middle")
    env = [(30 - 7.5 * z, z) for z in (0, 6)]
    par = [(30, 0), (15, 1.5), (15 - 6 * 4.5, 6)]
    # CIN (parcel colder, 1.5 to 4 km) and CAPE (parcel warmer, above 4 km).
    body += f'<polygon points="{px(15):.1f},{py(1.5):.1f} {px(18.75):.1f},{py(1.5):.1f} {px(0):.1f},{py(4):.1f}" fill="{BLUE}" opacity="0.55"/>'
    body += f'<polygon points="{px(0):.1f},{py(4):.1f} {px(-12):.1f},{py(6):.1f} {px(-15):.1f},{py(6):.1f}" fill="{RED}" opacity="0.55"/>'
    body += path("M " + " L ".join(f"{px(t):.1f} {py(z):.1f}" for t, z in env), "#ffffff", 4)
    body += path("M " + " L ".join(f"{px(t):.1f} {py(z):.1f}" for t, z in par[:2]), GREEN, 4)
    body += path("M " + " L ".join(f"{px(t):.1f} {py(z):.1f}" for t, z in par[1:]), ICE, 4, dash="9 5")
    body += circle(px(15), py(1.5), 7, GOLD)
    body += text(px(15) - 14, py(1.5) + 5, "LCL 1.5 km: parcel hits its dew point", 13, GOLD, "bold", "end")
    body += circle(px(0), py(4.0), 7, GOLD)
    body += text(px(0) + 14, py(4.0) + 5, "LFC 4 km: parcel becomes warmer", 13, GOLD, "bold")
    body += text(px(-3), py(5.3), "CAPE (parcel warmer)", 14, "#ff9d9d", "bold")
    body += text(px(14), py(2.9), "CIN (parcel colder)", 14, "#9fd0ff", "bold")
    rx = 720
    legend = [
        ("#ffffff", "Environment: cools 7.5 C/km (measured by the balloon)"),
        (GREEN, "Parcel, DRY: cools 10 C/km until saturated"),
        (ICE, "Parcel, MOIST: cools ~6 C/km once cloudy"),
    ]
    for i, (c, t) in enumerate(legend):
        body += line(rx, 140 + i * 56, rx + 34, 140 + i * 56, c, 4)
        body += para(rx + 46, 135 + i * 56, t, 34, 14, TEXT)
    body += card(rx, 320, 310, 150, "Why it's 'conditionally unstable'", "ELR 7.5 sits between the moist rate (6) and the dry rate (10): stable until the parcel is lifted to the LFC, then it takes off on its own.", GOLD, body_size=13)
    body += card(rx, 490, 310, 90, "Start: 30 C, dew point 18 C", "gap of 12 C closes ~8 C/km: cloud base ~1.5 km", COLD, body_size=13)
    return canvas(w, h, "Lapse rates and a lifted parcel", "Compare the parcel with its surroundings: warmer keeps rising, colder sinks back.", body)


# ------------------------------------------------------------ the Stuve diagram

_KAPPA = 0.286
_EPS = 0.622


def _es(t_c: float) -> float:
    return 6.112 * math.exp(17.67 * t_c / (t_c + 243.5))


def _ws(t_c: float, p: float) -> float:
    e = _es(t_c)
    return _EPS * e / (p - e)


def _moist_adiabat(t0_c: float, p0: float = 1000.0, p_top: float = 200.0) -> list[tuple[float, float]]:
    """Temperature (C) along a saturated adiabat, stepping up in pressure."""
    rd, cp, lv = 287.0, 1005.0, 2.5e6
    t = t0_c + 273.15
    p = p0
    out = [(p, t - 273.15)]
    while p > p_top:
        dp = -5.0
        ws = _ws(t - 273.15, p)
        dtdp = (rd * t + lv * ws) / (p * (cp + lv * lv * ws * _EPS / (rd * t * t)))
        t += dtdp * dp
        p += dp
        out.append((p, t - 273.15))
    return out


def stuve_diagram() -> str:
    w, h = 1060, 660
    x0, y0, pw, ph = 90, 100, 640, 470
    tmin, tmax = -40.0, 40.0
    p_bot, p_top = 1050.0, 200.0
    yb = p_bot**_KAPPA
    yt = p_top**_KAPPA

    def px(t: float) -> float:
        return x0 + (t - tmin) / (tmax - tmin) * pw

    def py(p: float) -> float:
        return y0 + ph - (p**_KAPPA - yt) / (yb - yt) * ph

    body = '<defs><clipPath id="plot">' + f'<rect x="{x0}" y="{y0}" width="{pw}" height="{ph}"/></clipPath></defs>'
    body += rect(x0, y0, pw, ph, fill="#0f2742", stroke=PANEL_EDGE, rx=2)
    g = '<g clip-path="url(#plot)">'
    for t in range(-40, 41, 10):
        g += line(px(t), y0, px(t), y0 + ph, MUTED, 1) .replace('stroke-width="1"', 'stroke-width="1" opacity="0.35"')
    for p in (1000, 850, 700, 500, 300):
        g += line(x0, py(p), x0 + pw, py(p), MUTED, 1).replace('stroke-width="1"', 'stroke-width="1" opacity="0.35"')
    # Dry adiabats: constant potential temperature, straight lines.
    for theta_c in range(-30, 131, 20):
        pts = []
        for p in (1050, 200):
            pts.append((theta_c + 273.15) * (p / 1000.0) ** _KAPPA - 273.15)
        g += line(px(pts[0]), py(1050), px(pts[1]), py(200), LEAF, 1.5)
    # Moist adiabats.
    for t0 in (-10, 0, 10, 20, 30):
        pts = _moist_adiabat(t0)
        g += path("M " + " L ".join(f"{px(t):.1f} {py(p):.1f}" for p, t in pts), ICE, 1.6, dash="6 4")
    # Saturation mixing-ratio lines (g/kg).
    for wr in (1, 2, 4, 8, 16):
        pts = []
        for p in range(1050, 399, -25):
            e = p * wr / (622.0 + wr)
            lnr = math.log(e / 6.112)
            pts.append((p, 243.5 * lnr / (17.67 - lnr)))
        g += path("M " + " L ".join(f"{px(t):.1f} {py(p):.1f}" for p, t in pts), PURPLE, 1.6, dash="2 4")
    # A lifted parcel: 28 C with 12 g/kg of vapor at 1000 hPa.
    t_sfc, w_sfc = 28.0, 12.0
    lcl_p = 1000.0
    for p10 in range(10000, 4000, -10):
        p = p10 / 10.0
        t_dry = (t_sfc + 273.15) * (p / 1000.0) ** _KAPPA - 273.15
        e = p * w_sfc / (622.0 + w_sfc)
        lnr = math.log(e / 6.112)
        td = 243.5 * lnr / (17.67 - lnr)
        if t_dry <= td:
            lcl_p = p
            break
    t_lcl = (t_sfc + 273.15) * (lcl_p / 1000.0) ** _KAPPA - 273.15
    g += path(f"M {px(t_sfc):.1f} {py(1000):.1f} L {px(t_lcl):.1f} {py(lcl_p):.1f}", WARM, 4)
    # Moist ascent from the LCL: pick the adiabat through (lcl_p, t_lcl).
    up = []
    t = t_lcl + 273.15
    p = lcl_p
    while p > 250:
        up.append((p, t - 273.15))
        ws = _ws(t - 273.15, p)
        dtdp = (287.0 * t + 2.5e6 * ws) / (p * (1005.0 + 2.5e6**2 * ws * _EPS / (287.0 * t * t)))
        t += dtdp * -5.0
        p -= 5.0
    g += path("M " + " L ".join(f"{px(t):.1f} {py(p):.1f}" for p, t in up), RED, 4)
    g += "</g>"
    body += g
    body += circle(px(t_sfc), py(1000), 6, WARM)
    body += text(px(t_sfc) - 10, py(1000) + 22, "parcel starts: 28 C, 12 g/kg", 13, WARM, "bold", "end")
    body += circle(px(t_lcl), py(lcl_p), 7, GOLD)
    body += text(px(t_lcl) - 12, py(lcl_p) - 10, f"LCL ~{lcl_p:.0f} hPa", 14, GOLD, "bold", "end")
    for p in (1000, 850, 700, 500, 300):
        body += text(x0 - 8, py(p) + 5, str(p), 13, MUTED, anchor="end")
    for wr in (1, 2, 4, 8, 16):
        e = 1050 * wr / (622.0 + wr)
        lnr = math.log(e / 6.112)
        body += text(px(243.5 * lnr / (17.67 - lnr)), y0 + ph - 6, str(wr), 13, PURPLE, "bold", "middle")
    for t in range(-40, 41, 20):
        body += text(px(t), y0 + ph + 20, f"{t}", 13, MUTED, anchor="middle")
    body += text(x0 + pw / 2, y0 + ph + 42, "temperature (C)", 14, MUTED, anchor="middle")
    body += text(x0 - 8, y0 - 8, "hPa", 13, MUTED, anchor="end")
    rx = 760
    items = [
        (MUTED, "", "Isotherms: vertical lines of equal temperature"),
        (MUTED, "", "Isobars: horizontal lines of equal pressure"),
        (LEAF, "", "Dry adiabats: straight lines sloping up to the left"),
        (ICE, "6 4", "Moist adiabats: curved dashed lines"),
        (PURPLE, "2 4", "Mixing-ratio lines (1, 2, 4, 8, 16 g/kg): nearly vertical dots"),
    ]
    body += text(rx, 118, "The five line families", 17, GOLD, "bold")
    for i, (c, d, t) in enumerate(items):
        yy = 150 + i * 62
        body += line(rx, yy, rx + 40, yy, c, 3, d)
        body += para(rx + 54, yy - 5, t, 30, 13, TEXT)
    body += rect(rx, 470, 290, 110, fill=PANEL, stroke=PANEL_EDGE)
    body += text(rx + 14, 494, "Following the parcel", 15, GOLD, "bold")
    body += para(rx + 14, 514, "Orange: dry adiabat up from the ground. Where it meets the mixing-ratio line is the LCL. Red: moist adiabat above it.", 38, 13, TEXT)
    return canvas(w, h, "Reading a Stuve diagram", "Pressure runs up the side; a lifted parcel follows the adiabats.", body)


INFOGRAPHICS: dict[str, tuple[str, Callable[[], str]]] = {
    "atmosphere_layers": ("Layers of the atmosphere and the temperature profile, with the tropopause as the lid.", atmosphere_layers),
    "latent_heat": ("Latent heat: which phase changes absorb heat and which release it.", latent_heat),
    "humidity_capacity": ("Warm air holds more vapor: the same 7 g/kg gives different relative humidity, and the dew point.", humidity_capacity),
    "pressure_height": ("Pressure falls with height: about half is gone every 5.5 km.", pressure_height),
    "lifting_mechanisms": ("Four ways to lift air: convection, orographic, frontal and convergence.", lifting_mechanisms),
    "highs_lows": ("Winds around highs and lows in the Northern Hemisphere.", highs_lows),
    "three_cell": ("The three-cell model of global circulation and the surface wind belts.", three_cell),
    "lapse_rates": ("Lapse rates and a lifted parcel: LCL, LFC, CIN and CAPE.", lapse_rates),
    "stuve_diagram": ("How to read a Stuve diagram: the five line families and a lifted parcel.", stuve_diagram),
}


# Unit 2 (Observing & Forecasting) infographics live in their own module.
from app.content.meteorology.infographics_unit2 import INFOGRAPHICS_UNIT2  # noqa: E402

INFOGRAPHICS.update(INFOGRAPHICS_UNIT2)
from app.content.meteorology.infographics_unit3 import INFOGRAPHICS_UNIT3  # noqa: E402

INFOGRAPHICS.update(INFOGRAPHICS_UNIT3)
from app.content.meteorology.infographics_unit4 import INFOGRAPHICS_UNIT4  # noqa: E402

INFOGRAPHICS.update(INFOGRAPHICS_UNIT4)
from app.content.meteorology.infographics_unit5 import INFOGRAPHICS_UNIT5  # noqa: E402

INFOGRAPHICS.update(INFOGRAPHICS_UNIT5)
from app.content.meteorology.infographics_unit6 import INFOGRAPHICS_UNIT6  # noqa: E402

INFOGRAPHICS.update(INFOGRAPHICS_UNIT6)
