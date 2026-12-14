"""Infographics for Unit 3 (What Sets Up Storms): air masses, fronts,
the cyclone life cycle, jet streaks, upper-air chart levels, ENSO, the rain
shadow, cloud families and the anatomy of a storm cloud. Same deterministic
SVG helpers as infographics.py; numbers are standard NOAA / NWS values.
"""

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

# ------------------------------------------------------------ air masses


def air_mass_table() -> str:
    w, h = 1100, 690
    data = [
        ("cA  continental Arctic", "Arctic basin, Greenland, Antarctica", "Extremely cold, extremely dry, very stable. Rare deep outbreaks bring the coldest winter air.", ICE),
        ("cP  continental polar", "Northern Canada, Siberia", "Cold, dry, stable. Winter cold waves; clear skies and big nighttime cooling.", COLD),
        ("mP  maritime polar", "North Pacific and North Atlantic", "Cool and moist. Pacific mP brings clouds and drizzle to the West Coast; Atlantic mP feeds nor'easters.", BLUE),
        ("mT  maritime tropical", "Gulf of Mexico, Caribbean, subtropical Atlantic and Pacific", "Warm, humid and unstable. The fuel for most U.S. severe storms, floods and summer humidity.", WARM),
        ("cT  continental tropical", "Mexico and the desert Southwest", "Hot, dry and unstable near the ground. Summer heat and the dry side of the dryline.", RED),
        ("mE  maritime equatorial", "Near the equator over oceans", "Very warm and very humid with deep convection; source of tropical storms.", LEAF),
    ]
    body = text(32, 104, "First letter: c = continental (dry) or m = maritime (moist). Second: A, P, T, E = Arctic, polar, tropical, equatorial (cold to hot).", 14, TEXT)
    for i, (name, src, desc, col) in enumerate(data):
        cx = 30 + (i % 3) * 350
        cy = 124 + (i // 3) * 220
        body += rect(cx, cy, 335, 205)
        body += f'<rect x="{cx}" y="{cy}" width="335" height="8" rx="3" fill="{col}"/>'
        body += text(cx + 16, cy + 38, name, 18, col, "bold")
        body += text(cx + 16, cy + 62, "Source", 13, MUTED, "bold")
        body += para(cx + 16, cy + 80, src, 40, 14, TEXT)
        body += text(cx + 16, cy + 124, "Character", 13, MUTED, "bold")
        body += para(cx + 16, cy + 142, desc, 40, 14, TEXT)
    body += card(30, 570, 1040, 78, "Modification", "Air masses change as they travel: cold cP over warm lakes becomes moist, unstable cPk (lake-effect snow).", GOLD, body_size=13)
    return canvas(w, h, "The six air masses", "Where each forms and what it brings. Temperature and moisture come from the source region.", body)


# ------------------------------------------------------------ fronts


def _front_panel(px: int, py: int, kind: str) -> str:
    pw, ph = 510, 250
    g = py + 215
    body = rect(px, py, pw, ph)
    if kind == "cold":
        body += f'<polygon points="{px + 20},{g} {px + 300},{g} {px + 270},{g - 105} {px + 20},{g - 105}" fill="{COLD}" opacity="0.55"/>'
        body += line(px + 300, g, px + 270, g - 105, BLUE, 4)
        for i in range(3):
            body += circle(px + 268 + i * 22, g - 130 + (i % 2) * 12, 24, CLOUD, opacity=0.9)
        body += text(px + 20, py + 28, "Cold front: steep nose, fast, narrow", 17, COLD, "bold")
        body += text(px + 60, g - 40, "cold, dense air", 15, TEXT, "bold")
        body += text(px + 330, g - 40, "warm air", 15, TEXT, "bold")
        body += line(px + 80, g - 140, px + 130, g - 140, BLUE, 3, arrow=True)
        body += text(px + 80, g - 150, "moves this way", 13, MUTED)
        body += text(px + 310, g - 75, "heavy showers, thunderstorms", 13, GOLD, "bold")
        body += text(px + 20, g + 28, "slope about 1:50 to 1:100, speed 25-35 mph", 13, MUTED)
    else:
        body += f'<polygon points="{px + 100},{g} {px + 490},{g} {px + 490},{g - 100}" fill="{COLD}" opacity="0.55"/>'
        body += line(px + 100, g, px + 490, g - 100, RED, 4)
        for i in range(4):
            body += circle(px + 150 + i * 80, g - 25 - i * 22, 15, CLOUD, opacity=0.85)
        body += text(px + 20, py + 28, "Warm front: gentle slope, slow, wide", 17, WARM, "bold")
        body += text(px + 330, g - 25, "cold air", 15, TEXT, "bold")
        body += text(px + 120, g - 130, "warm air rises over the wedge", 15, TEXT, "bold")
        body += line(px + 120, g - 160, px + 70, g - 160, RED, 3, arrow=True)
        body += text(px + 130, g - 165, "front moves this way", 13, MUTED)
        body += text(px + 20, g - 60, "steady rain", 13, GOLD, "bold")
        body += text(px + 260, g - 105, "cirrus first, then As, Ns", 13, GOLD, "bold")
        body += text(px + 20, g + 28, "slope about 1:200, speed 10-20 mph", 13, MUTED)
    body += line(px + 10, g, px + pw - 10, g, MUTED, 3)
    return body


def fronts() -> str:
    w, h = 1100, 700
    body = _front_panel(30, 100, "cold") + _front_panel(560, 100, "warm")
    heads = ["Change as it passes", "Cold front", "Warm front"]
    rows = [
        ("Temperature", "drops sharply", "rises, then steady"),
        ("Pressure", "falls, then jumps up", "falls, then levels off"),
        ("Wind", "shifts S or SW to W or NW, gusty", "shifts E or SE to S or SW"),
        ("Dew point", "drops (drier air)", "rises (more humid)"),
        ("Weather", "brief storms, then clearing", "long rain or snow, then fog or clearing"),
    ]
    body += rect(30, 366, 1040, 316, fill=PANEL, stroke=PANEL_EDGE)
    for x, hd in zip((46, 210, 640), heads, strict=True):
        body += text(x, 396, hd, 16, GOLD, "bold")
    for i, (a, b, c) in enumerate(rows):
        y = 430 + i * 38
        body += line(46, y - 20, 1054, y - 20, PANEL_EDGE, 1)
        body += text(46, y, a, 15, TEXT, "bold")
        body += text(210, y, b, 15, TEXT)
        body += text(640, y, c, 15, TEXT)
    body += text(46, 650, "Stationary front: little movement, long wet spells. Occluded front: a cold front overtakes a warm front and lifts the warm air off the ground.", 13, MUTED)
    body += text(46, 670, "Dryline: the edge of dry cT air and moist mT air on the Plains; it is not a temperature front, and it triggers spring storms.", 13, MUTED)
    return canvas(w, h, "Cold and warm fronts, side by side", "Cross-sections of the two main fronts and what changes at a station when each passes.", body)


# ------------------------------------------------------------ cyclone life cycle


def _stage(x: int, y: int, i: int) -> str:
    pw, ph = 200, 185
    body = rect(x, y, pw, ph)
    lx, ly = x + 90, y + 85
    if i == 0:
        body += line(x + 12, ly, lx, ly, BLUE, 4)
        body += line(lx, ly, x + pw - 12, ly, RED, 4)
        body += text(x + 14, ly - 30, "cold air", 13, COLD, "bold")
        body += text(x + 14, ly + 40, "warm air", 13, WARM, "bold")
    elif i == 1:
        body += line(x + 12, ly + 8, lx, ly - 8, BLUE, 4)
        body += line(lx, ly - 8, x + pw - 12, ly + 20, RED, 4)
        body += circle(lx, ly - 8, 7, PURPLE)
    elif i == 2:
        body += line(lx, ly, lx - 60, ly + 70, BLUE, 4)
        body += line(lx, ly, lx + 85, ly + 16, RED, 4)
        body += f'<polygon points="{lx},{ly} {lx - 60},{ly + 70} {lx + 85},{ly + 70} {lx + 85},{ly + 16}" fill="{WARM}" opacity="0.25"/>'
        body += circle(lx, ly, 8, PURPLE)
        body += text(lx + 8, ly + 56, "warm sector", 13, WARM, "bold")
    elif i == 3:
        tx, ty = lx + 20, ly + 35
        body += line(lx, ly, tx, ty, PURPLE, 4)
        body += line(tx, ty, tx - 50, ty + 42, BLUE, 4)
        body += line(tx, ty, tx + 65, ty + 8, RED, 4)
        body += circle(lx, ly, 8, PURPLE)
        body += text(tx + 8, ty - 8, "triple point", 13, TEXT)
    else:
        body += path(f"M {lx + 12} {ly + 12} Q {lx - 24} {ly + 24} {lx - 20} {ly - 4} Q {lx} {ly - 26} {lx + 16} {ly - 4}", PURPLE, 4)
        body += circle(lx, ly, 8, PURPLE)
        body += text(x + 14, y + ph - 14, "cold air all around", 13, COLD, "bold")
    return body


def cyclone_life_cycle() -> str:
    w, h = 1100, 690
    names = [
        ("1. Stationary front", "cold and warm air side by side, winds blowing in opposite directions"),
        ("2. Cyclogenesis", "a wave forms; pressure drops at the crest"),
        ("3. Open wave", "cold and warm fronts, warm sector between"),
        ("4. Occlusion", "the faster cold front overtakes the warm front; the storm is strongest"),
        ("5. Dissipation", "cold air cuts the low off from warm air; it fills and fades"),
    ]
    body = ""
    for i, (n, d) in enumerate(names):
        x = 30 + i * 208
        body += _stage(x, 100, i)
        body += text(x + 4, 308, n, 15, GOLD, "bold")
        body += para(x + 4, 328, d, 21, 13, TEXT)
    body += card(30, 400, 510, 240, "Weather around a mature low", "North and northeast: widest precipitation shield, snow in winter, wind from the NE.\nAhead of the warm front: steady rain and falling pressure.\nWarm sector: warm, humid mT air; spring tornado risk near the triple point.\nBehind the cold front: clearing, cold, gusty NW winds.", GOLD, body_size=14)
    body += card(560, 400, 510, 240, "Where U.S. lows form", "Lee of the Rockies (Colorado low, Alberta clipper): air stretched on the lee slope spins up.\nTexas panhandle hook and Gulf lows: heavy rain, snow and ice.\nCape Hatteras: cold land meets the warm Gulf Stream, the nor'easter nursery.\nExtratropical cyclones get energy from temperature contrast; hurricanes get it from latent heat.", COLD, body_size=14)
    return canvas(w, h, "Life of a mid-latitude cyclone", "The Norwegian model in five stages, and the weather around a mature low.", body)


# ------------------------------------------------------------ jet streak


def jet_streak() -> str:
    w, h = 1100, 670
    body = rect(30, 100, 600, 520)
    cx, cy = 330, 360
    body += f'<ellipse cx="{cx}" cy="{cy}" rx="240" ry="38" fill="{GOLD}" opacity="0.3" stroke="{GOLD}" stroke-width="2"/>'
    body += line(60, cy, 600, cy, GOLD, 4, arrow=True)
    body += text(cx, cy - 50, "JET STREAK", 17, GOLD, "bold", "middle")
    body += line(cx, 150, cx, 570, MUTED, 1, dash="6 6")
    quads = [
        (80, 150, "Left entrance", "convergence: sinking", ICE, False),
        (350, 150, "Left exit", "divergence: RISING", WARM, True),
        (80, 440, "Right entrance", "divergence: RISING", WARM, True),
        (350, 440, "Right exit", "convergence: sinking", ICE, False),
    ]
    for x, y, n, d, col, rise in quads:
        body += rect(x, y, 240, 100, fill=col if rise else PANEL, stroke=col, opacity=0.35 if rise else 1)
        body += text(x + 14, y + 36, n, 17, col, "bold")
        body += text(x + 14, y + 64, d, 15, TEXT, "bold" if rise else "normal")
    body += text(60, 130, "ENTRANCE: air speeds up", 14, MUTED, "bold")
    body += text(350, 130, "EXIT: air slows down", 14, MUTED, "bold")
    body += text(330, 612, "Wind flows left to right (west to east); left and right are as you look downstream.", 13, MUTED, anchor="middle")
    body += card(650, 100, 420, 150, "Memory aid", "Right in, left out: the right entrance and the left exit quadrants have upper divergence, rising air, falling surface pressure, and storms.", GOLD, body_size=14)
    body += card(650, 270, 420, 170, "Troughs and ridges", "Air spreads apart (diverges) aloft between a trough and the ridge east of it, so surface lows form east of upper troughs. Fair weather lies west of the trough where air converges and sinks.", COLD, body_size=14)
    body += card(650, 460, 420, 160, "Jet facts", "Near the tropopause, 9 to 12 km. West to east in both hemispheres. Strongest in winter. Polar jet 40 to 60 degrees, subtropical jet 20 to 30 degrees.", LEAF, body_size=14)
    return canvas(w, h, "Jet streak quadrants", "Where air rises and sinks around the fastest part of a jet.", body)


# ------------------------------------------------------------ upper-air levels


def upper_air_levels() -> str:
    w, h = 1100, 640
    body = rect(30, 100, 1040, 520)
    top, bottom = 140, 590
    scale = (bottom - top) / 13.0
    ax = 150
    body += line(ax, top - 10, ax, bottom, MUTED, 3)
    for km in range(0, 14, 2):
        y = bottom - km * scale
        body += line(ax - 8, y, ax + 8, y, MUTED, 2)
        body += text(ax - 16, y + 5, f"{km} km", 13, MUTED, anchor="end")
    levels = [
        (12.0, "200 hPa", "about 12 km", "subtropical jet; tops of tropical systems; hurricane outflow", PURPLE),
        (9.7, "300 / 250 hPa", "about 9 to 10.5 km", "polar jet and jet streaks; upper divergence; isotachs", GOLD),
        (5.5, "500 hPa", "about 5.5 km", "the main chart: troughs, ridges, shortwaves, vorticity, steering flow", COLD),
        (3.0, "700 hPa", "about 3 km", "mid-level moisture and vertical motion; the cap (+10 C or warmer)", GREEN),
        (1.5, "850 hPa", "about 1.5 km", "low-level temperature and moisture; the low-level jet; 0 C line", WARM),
    ]
    for km, name, ht, use, col in levels:
        y = bottom - km * scale
        body += circle(ax, y, 8, col)
        body += line(ax + 8, y, 260, y, col, 2)
        body += text(272, y - 4, f"{name}  ({ht})", 17, col, "bold")
        body += text(272, y + 18, use, 14, TEXT)
    body += text(ax, 118, "Height above sea level", 14, MUTED, "bold", "middle")
    body += text(1040, 582, "Contours show the height of the pressure surface:", 13, MUTED, anchor="end")
    body += text(1040, 602, "high heights = warm column (ridge); low heights = cold (trough).", 13, MUTED, anchor="end")
    return canvas(w, h, "Upper-air chart levels", "Standard pressure charts, their approximate heights, and what forecasters use each for.", body)


# ------------------------------------------------------------ ENSO


def enso_phases() -> str:
    w, h = 1100, 680
    body = ""
    panels = [
        ("Neutral", COLD, (80, 70), "strong trades, upwelling off Peru", 0.55),
        ("El Nino (warm)", WARM, (170, 60), "weak trades, warm water moves east", 0.2),
        ("La Nina (cold)", BLUE, (70, 70), "stronger trades and upwelling", 0.9),
    ]
    for i, (name, col, cloud, note, tilt) in enumerate(panels):
        px = 30 + i * 352
        body += rect(px, 100, 340, 330)
        body += text(px + 16, 130, name, 19, col, "bold")
        sea, floor = 260, 410
        body += f'<rect x="{px + 12}" y="{sea}" width="316" height="{floor - sea}" fill="{COLD}" opacity="0.25"/>'
        # warm layer: deep in the west (left), shallow in the east (right) when tilt is large
        left_depth = 40 + 70 * (0.5 + tilt / 2) * 0.9
        right_depth = 40 - 30 * tilt + 60 * (1 - tilt) * 0.3
        d = f"M {px + 12} {sea} L {px + 328} {sea} L {px + 328} {sea + right_depth} L {px + 12} {sea + left_depth} Z"
        body += f'<path d="{d}" fill="{WARM}" opacity="0.45"/>'
        body += line(px + 12, sea + left_depth, px + 328, sea + right_depth, GOLD, 3)
        body += text(px + 18, sea + left_depth - 10, "thermocline", 13, GOLD, "bold")
        body += circle(px + cloud[0], 205, 22, CLOUD)
        body += circle(px + cloud[0] + 24, 212, 18, CLOUD)
        body += circle(px + cloud[0] - 24, 212, 18, CLOUD)
        body += line(px + cloud[0], 232, px + cloud[0], 175, ICE, 3, arrow=True)
        body += text(px + cloud[0], 160, "rising air, storms", 13, TEXT, "bold", "middle")
        body += text(px + 18, 392, "Indonesia", 13, MUTED)
        body += text(px + 322, 392, "S. America", 13, MUTED, anchor="end")
        body += line(px + 300, 238, px + 40, 238, MUTED, 2, arrow=True)
        body += text(px + 170, 252, "trade winds blow east to west", 13, MUTED, anchor="middle")
        body += text(px + 16, 418, note, 13, TEXT)
    body += rect(30, 450, 1040, 210, fill=PANEL, stroke=PANEL_EDGE)
    body += text(46, 480, "Typical U.S. winter effects (tendencies, not guarantees)", 17, GOLD, "bold")
    effects = [
        ("El Nino", "wetter southern tier (California, Gulf coast); fewer Atlantic hurricanes (more shear); milder north."),
        ("La Nina", "drier south and Southwest, more wildfire; wetter Pacific Northwest and Ohio Valley; more Atlantic hurricanes."),
        ("Rule", "Nino 3.4 anomaly of +0.5 C (El Nino) or -0.5 C (La Nina) for five overlapping 3-month seasons (ONI)."),
    ]
    for i, (a, b) in enumerate(effects):
        y = 515 + i * 46
        body += text(46, y, a, 15, WARM if i == 0 else (BLUE if i == 1 else GOLD), "bold")
        body += para(150, y, b, 100, 14, TEXT)
    return canvas(w, h, "ENSO: neutral, El Nino and La Nina", "Cross-sections of the tropical Pacific. Warm water and rising air shift east in El Nino.", body)


# ------------------------------------------------------------ rain shadow


def rain_shadow() -> str:
    w, h = 1100, 600
    body = rect(30, 100, 740, 470)
    g = 520
    body += f'<polygon points="50,{g} 210,{g} 400,200 590,{g} 750,{g} 750,545 50,545" fill="#34506e"/>'
    body += f'<polygon points="210,{g} 400,200 590,{g}" fill="#4a6a8c" stroke="{MUTED}" stroke-width="2"/>'
    body += line(70, 430, 230, 330, ICE, 3, arrow=True)
    body += text(60, 300, "windward: air rises", 14, TEXT, "bold")
    body += line(500, 300, 740, 470, WARM, 3, arrow=True)
    body += text(560, 280, "lee: air sinks", 14, TEXT, "bold")
    body += circle(330, 360, 24, CLOUD) + circle(360, 345, 28, CLOUD) + circle(395, 335, 26, CLOUD)
    body += line(360, 380, 335, 440, RAIN, 3)
    body += line(345, 385, 320, 445, RAIN, 3)
    marks = [
        (80, 500, "start", 60, "Sea level", "20 C, dew point 12 C"),
        (275, 410, "end", 262, "LCL 1,000 m", "10 C, cloud forms"),
        (400, 200, "start", 400, "Summit 3,000 m", "-2 C, saturated"),
        (680, 500, "end", 740, "Lee sea level", "28 C, dew point about 4 C"),
    ]
    for dx, dy, anc, tx, a_, t in marks:
        body += circle(dx, dy, 6, GOLD)
        ty = dy - 36 if dy < 300 else dy - 30
        body += text(tx, ty, a_, 14, GOLD, "bold", anc)
        body += text(tx, ty + 18, t, 13, TEXT, anchor=anc)
    body += card(790, 100, 280, 150, "Windward", "Rises at 10 C/km to the LCL, then 6 C/km in cloud. Rain and snow fall out. Lush slopes.", ICE, body_size=14)
    body += card(790, 270, 280, 150, "Lee", "Sinks and warms at the full 10 C/km with no cloud to evaporate: warmer and drier. Deserts.", WARM, body_size=14)
    body += card(790, 440, 280, 130, "Check", "Warming = (10 - 6) x 2 km of cloud = 8 C. RH falls from about 60% to about 20%.", GOLD, body_size=14)
    return canvas(w, h, "Rain shadow: air over a 3,000 m ridge", "Worked example: start 20 C with a 12 C dew point, condensed water falls out.", body)


# ------------------------------------------------------------ cloud families


def cloud_families() -> str:
    w, h = 1100, 650
    body = rect(30, 100, 1040, 520)
    top, bottom = 140, 590
    sc = (bottom - top) / 16.0
    body += line(110, top - 10, 110, bottom, MUTED, 3)
    for km in range(0, 17, 2):
        y = bottom - km * sc
        body += line(102, y, 118, y, MUTED, 2)
        body += text(94, y + 5, f"{km}", 13, MUTED, anchor="end")
    body += text(60, 120, "km", 14, MUTED, "bold")
    groups = [
        ("High", "5 to 13 km", "Cirrus, cirrostratus, cirrocumulus", "ice crystals; no precipitation reaches the ground", 5, 13, ICE),
        ("Middle", "2 to 7 km", "Altostratus, altocumulus", "droplets (often supercooled); light rain or snow, virga", 2, 7, BLUE),
        ("Low", "0 to 2 km", "Stratus, stratocumulus, nimbostratus", "droplets; drizzle, steady rain or snow", 0, 2, COLD),
        ("Vertical", "1 to 15 km", "Cumulus, congestus, cumulonimbus", "droplets below, ice above; showers, hail, thunder", 1, 15, WARM),
    ]
    for i, (name, rng, clouds, note, lo, hi, col) in enumerate(groups):
        x = 150 + i * 225
        y1, y2 = bottom - hi * sc, bottom - lo * sc
        body += rect(x, y1, 100, max(y2 - y1, 18), fill=col, stroke=col, rx=10, opacity=0.5)
        body += text(x + 50, 125, name, 17, col, "bold", "middle")
        body += text(x + 50, bottom + 20, rng, 13, MUTED, anchor="middle")
        body += para(x + 110, (260, 430, 470, 300)[i], clouds, 18, 13, col, "bold")
        body += para(x + 110, (260, 430, 470, 300)[i] + 56, note, 18, 13, TEXT)
    return canvas(w, h, "Cloud groups by height", "Four groups; cumulus and cumulonimbus are the clouds that span several levels.", body)


# ------------------------------------------------------------ storm cloud anatomy


def storm_cloud_anatomy() -> str:
    w, h = 1100, 700
    body = rect(30, 100, 1040, 400, fill="#12253f", stroke=PANEL_EDGE)
    g = 480
    body += line(30, g, 1070, g, "#4b7a4b", 6)
    body += f'<polygon points="360,{g - 150} 360,{g - 280} 560,{g - 280} 560,{g - 150}" fill="{CLOUD}" opacity="0.92"/>'
    for cx_, cy_, r_ in ((400, g - 285, 36), (460, g - 300, 42), (520, g - 285, 36)):
        body += circle(cx_, cy_, r_, CLOUD, opacity=0.92)
    body += circle(465, g - 338, 20, "#ffffff")
    body += f'<polygon points="340,{g - 282} 700,{g - 292} 1000,{g - 280} 700,{g - 255} 340,{g - 262}" fill="{CLOUD}" opacity="0.85"/>'
    for i in range(6):
        body += circle(610 + i * 55, g - 242 + (i % 2) * 6, 16, CLOUD, opacity=0.8)
    body += f'<polygon points="340,{g - 150} 570,{g - 150} 570,{g - 165} 340,{g - 165}" fill="#33415c"/>'
    body += f'<polygon points="390,{g - 150} 480,{g - 150} 462,{g - 100} 408,{g - 100}" fill="#8aa3c2"/>'
    for i in range(10):
        body += line(500 + i * 12, g - 148, 485 + i * 12, g - 4, RAIN, 2)
    for sx, sy in ((330, g - 70), (365, g - 52), (300, g - 45)):
        body += circle(sx, sy, 12, "#7f93ad", opacity=0.8)
    body += line(300, g - 128, 392, g - 125, GOLD, 1)
    body += line(250, g - 48, 286, g - 46, GOLD, 1)
    body += line(640, g - 66, 600, g - 60, GOLD, 1)
    body += line(758, g - 300, 740, g - 285, GOLD, 1)
    body += line(640, g - 225, 650, g - 240, GOLD, 1)
    labels = [
        (500, 134, "Overshooting top: very strong updraft"),
        (760, g - 312, "Anvil: spreads downwind at the tropopause"),
        (600, g - 205, "Mammatus: pouches from sinking air"),
        (50, g - 125, "Wall cloud: under the rain-free base"),
        (50, g - 42, "Scud: ragged, not rotating"),
        (645, g - 62, "Rain and hail core"),
    ]
    for ex, ey, label in labels:
        body += text(ex, ey, label, 14, GOLD, "bold")
    body += text(940, g + 16, "ground", 13, MUTED)
    body += card(30, 520, 510, 160, "Wall cloud means tornado risk", "Hangs below the updraft in the rain-free part of the storm, roughly circular, air rises into it and it may rotate. Usually on the inflow (south or southwest) side.", COLD, body_size=14)
    body += card(560, 520, 510, 160, "Shelf cloud means a wind gust", "Wedge on the leading edge of the storm, attached to it, smooth top and ragged underside. Cold outflow lifts warm air; strong straight-line winds follow.", WARM, body_size=14)
    return canvas(w, h, "Anatomy of a storm cloud", "A cumulonimbus with the features tests like to match.", body)


INFOGRAPHICS_UNIT3: dict[str, tuple[str, Callable[[], str]]] = {
    "air_mass_table": ("The six air masses: source regions and characteristics.", air_mass_table),
    "fronts": ("Cold and warm front cross-sections and what changes at a station when each passes.", fronts),
    "cyclone_life_cycle": ("The five stages of a mid-latitude cyclone and the weather around a mature low.", cyclone_life_cycle),
    "jet_streak": ("Jet streak quadrants: rising air in the right entrance and left exit.", jet_streak),
    "upper_air_levels": ("Standard upper-air charts, their heights and uses.", upper_air_levels),
    "enso_phases": ("Neutral, El Nino and La Nina conditions in the tropical Pacific.", enso_phases),
    "rain_shadow": ("A worked rain-shadow example over a 3,000 m ridge.", rain_shadow),
    "cloud_families": ("Cloud groups by height.", cloud_families),
    "storm_cloud_anatomy": ("A cumulonimbus with overshooting top, anvil, mammatus, wall cloud and scud labeled.", storm_cloud_anatomy),
}
