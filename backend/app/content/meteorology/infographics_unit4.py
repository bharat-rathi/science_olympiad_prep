"""Infographics for Unit 4 (Thunderstorm Hazards): the storm life cycle and
types, supercell structure, lightning, winter precipitation profiles, hail
sizes, microbursts and damage patterns, and the EF scale. Same deterministic
SVG helpers as infographics.py; numbers are standard NOAA / NWS values.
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


def _cloud(cx: float, top: float, w: float, h: float, col: str = CLOUD, op: float = 0.92) -> str:
    """A puffy cloud that stays inside the box (cx - w/2, top, w, h)."""
    r1 = w * 0.18
    return (
        rect(cx - w / 2, top + r1, w, h - r1, fill=col, stroke="none", rx=18, opacity=op)
        + circle(cx - w * 0.2, top + r1, r1, col, opacity=op)
        + circle(cx + w * 0.12, top + r1 * 1.2, r1 * 1.2, col, opacity=op)
    )


# ------------------------------------------------------------ life cycle and types


def storm_life_cycle() -> str:
    w, h = 1100, 700
    body = ""
    stages = [
        ("1. Cumulus stage", "updrafts only", "10-15 min", 0),
        ("2. Mature stage", "updraft + downdraft; most intense", "15-30 min", 1),
        ("3. Dissipating stage", "downdrafts only", "10-20 min", 2),
    ]
    for i, (name, note, dur, k) in enumerate(stages):
        px = 30 + i * 352
        body += rect(px, 100, 340, 300)
        body += text(px + 16, 130, name, 18, GOLD, "bold")
        gx = px + 170
        top = 200 if k == 0 else 175
        body += _cloud(gx, top, 120 if k == 0 else 150, 85 if k == 0 else 115, CLOUD if k < 2 else "#9fb4cc")
        if k == 1:
            body += f'<polygon points="{gx - 40},{top + 22} {gx + 150},{top + 30} {gx + 40},{top + 46}" fill="{CLOUD}" opacity="0.8"/>'
        body += line(px + 12, 370, px + 328, 370, "#4b7a4b", 5)
        if k == 0:
            for dx in (-25, 0, 25):
                body += line(gx + dx, 365, gx + dx, 290, ICE, 3, arrow=True)
            body += text(px + 16, 392, "air drawn in from the sides", 13, TEXT)
        elif k == 1:
            for dx in (-35, -10):
                body += line(gx + dx, 365, gx + dx, 250, ICE, 3, arrow=True)
            for dx in (25, 50):
                body += line(gx + dx, 290, gx + dx, 360, WARM, 3, arrow=True)
                body += line(gx + dx - 6, 300, gx + dx - 12, 350, RAIN, 2)
            body += line(gx + 60, 366, px + 320, 366, COLD, 3, arrow=True)
            body += text(px + 16, 392, "heaviest rain, hail, lightning, gust front", 13, TEXT)
        else:
            for dx in (-30, 0, 30):
                body += line(gx + dx, 290, gx + dx, 360, WARM, 3, arrow=True)
            body += line(gx - 20, 366, px + 20, 366, COLD, 3, arrow=True)
            body += line(gx + 20, 366, px + 320, 366, COLD, 3, arrow=True)
            body += text(px + 16, 392, "cold outflow cuts off warm inflow", 13, TEXT)
        body += text(px + 16, 156, note, 14, TEXT)
        body += text(px + 324, 130, dur, 14, MUTED, anchor="end")
    # type table
    body += rect(30, 420, 1040, 260, fill=PANEL, stroke=PANEL_EDGE)
    heads = [("Storm type", 46), ("Shear", 250), ("Lasts", 400), ("Main threats", 520)]
    for hd, x in heads:
        body += text(x, 450, hd, 15, GOLD, "bold")
    rows = [
        ("Single cell (air-mass)", "weak", "30-60 min", "brief heavy rain, lightning; pulse storm: hail or microburst"),
        ("Multicell cluster", "moderate", "hours", "moderate hail, flash floods, gusts, weak tornadoes"),
        ("Squall line (multicell line)", "moderate", "hours", "straight-line wind, bow echoes, heavy rain"),
        ("Supercell", "strong, turning", "1 to 4+ hours", "giant hail, violent tornadoes, damaging wind"),
        ("MCS (100+ km)", "variable", "3 to 12+ hours", "widespread wind, heavy rain, flooding"),
    ]
    for i, r in enumerate(rows):
        y = 484 + i * 38
        body += line(46, y - 22, 1054, y - 22, PANEL_EDGE, 1)
        for (hd, x), v in zip(heads, r, strict=True):
            body += text(x, y, v, 14, TEXT, "bold" if x == 46 else "normal")
    body += text(46, 672, "Every cell dies by its own rain: precipitation loading and evaporative cooling make a downdraft that cuts off the warm inflow.", 13, MUTED)
    return canvas(w, h, "Thunderstorm life cycle and storm types", "Three stages of an ordinary cell, and how shear organizes storms.", body)


# ------------------------------------------------------------ supercell plan view


def supercell_plan() -> str:
    w, h = 1100, 680
    body = rect(30, 100, 680, 560, fill="#12253f", stroke=PANEL_EDGE)
    ux, uy = 330, 360
    body += f'<ellipse cx="{ux + 150}" cy="{uy - 110}" rx="170" ry="80" fill="{RAIN}" opacity="0.35"/>'
    body += f'<ellipse cx="{ux + 160}" cy="{uy - 120}" rx="75" ry="38" fill="{RED}" opacity="0.35"/>'
    body += text(ux + 150, uy - 150, "FFD: heavy rain and hail", 14, TEXT, "bold", "middle")
    body += path(f"M {ux + 40} {uy - 70} C {ux - 20} {uy - 110}, {ux - 90} {uy - 40}, {ux - 60} {uy + 20} C {ux - 40} {uy + 60}, {ux} {uy + 70}, {ux + 15} {uy + 52}", RAIN, 10)
    body += text(ux - 140, uy - 70, "hook echo", 14, TEXT, "bold")
    body += circle(ux, uy, 34, GOLD, opacity=0.35)
    body += circle(ux, uy, 34, "none", stroke=GOLD, stroke_width=3)
    body += text(ux, uy + 5, "UP", 16, GOLD, "bold", "middle")
    body += f'<polygon points="{ux + 14},{uy + 70} {ux + 36},{uy + 70} {ux + 25},{uy + 48}" fill="{RED}"/>'
    body += text(ux + 46, uy + 44, "tornado", 14, RED, "bold")
    body += line(ux - 190, uy - 20, ux - 50, uy + 30, WARM, 3, arrow=True)
    body += text(ux - 260, uy - 28, "RFD: dry, sinking", 14, WARM, "bold")
    body += line(ux + 200, uy + 190, ux + 50, uy + 90, LEAF, 4, arrow=True)
    body += text(ux + 110, uy + 215, "warm moist inflow", 14, LEAF, "bold")
    body += path(f"M {ux + 10} {uy + 60} Q {ux + 150} {uy + 110} {ux + 300} {uy + 50}", COLD, 3, dash="10 6")
    body += text(ux + 305, uy + 64, "FFD gust front", 13, COLD, "bold")
    body += path(f"M {ux + 10} {uy + 60} Q {ux - 60} {uy + 130} {ux - 130} {uy + 210}", COLD, 3, dash="10 6")
    body += text(ux - 250, uy + 215, "RFD gust front", 13, COLD, "bold")
    body += line(560, 160, 640, 130, MUTED, 3, arrow=True)
    body += text(560, 178, "storm motion", 13, MUTED)
    body += text(60, 130, "Plan view, north at top. Tornado forms near the RFD-updraft boundary.", 13, MUTED)
    types = [
        ("LP (low precipitation)", "Sparse rain; sculpted, striated updraft; weak or no hook. Large hail, funnels. Dry High Plains.", ICE),
        ("Classic", "Rain-free base, wall cloud, clear slot, hook echo. Large hail, strongest long-lived tornadoes.", GOLD),
        ("HP (high precipitation)", "Rain wraps around the updraft; kidney-bean echo. Rain-wrapped tornadoes, flash floods, damaging hail and wind. Moist East.", BLUE),
    ]
    for i, (a, b, col) in enumerate(types):
        body += card(730, 100 + i * 150, 340, 140, a, b, col, body_size=13)
    body += card(730, 550, 340, 110, "Rotation", "Shear spins air; the updraft tilts and stretches it into a 2-10 km mesocyclone. Updrafts reach 25-40 m/s.", PURPLE, body_size=13)
    return canvas(w, h, "Supercell structure", "The parts of a classic supercell seen from above, and the three supercell types.", body)


# ------------------------------------------------------------ lightning


def lightning_flash() -> str:
    w, h = 1100, 700
    body = rect(30, 100, 560, 560, fill="#12253f", stroke=PANEL_EDGE)
    body += _cloud(300, 125, 330, 170, "#4a5f7e", 0.9)
    body += text(300, 175, "+  +  +  +", 22, RED, "bold", "middle")
    body += text(270, 235, "-  -  -  -  -  -", 22, BLUE, "bold", "middle")
    body += text(300, 280, "+ +", 18, RED, "bold", "middle")
    body += text(472, 232, "main negative", 13, TEXT, "bold")
    body += text(472, 250, "(-10 to -25 C)", 13, MUTED)
    body += text(472, 172, "ice, anvil: +", 13, TEXT, "bold")
    body += line(30, 610, 590, 610, "#4b7a4b", 8)
    body += text(60, 640, "+   +   +   +   +   +   +   +  induced positive charge on the ground", 13, RED, "bold")
    pts = [(300, 295), (292, 330), (312, 355), (298, 385), (322, 410), (305, 440), (326, 470), (310, 505), (318, 540), (306, 575)]
    body += path("M " + " L ".join(f"{x} {y}" for x, y in pts), GOLD, 3)
    body += path("M 312 355 L 345 385 L 338 420", GOLD, 2)
    body += path("M 322 410 L 360 440", GOLD, 2)
    body += line(380, 610, 380, 560, ICE, 3)
    body += line(440, 610, 440, 575, ICE, 3)
    body += text(400, 548, "streamers rise from", 13, ICE, "bold")
    body += text(400, 566, "tall objects", 13, ICE, "bold")
    body += line(250, 590, 250, 330, "#ffffff", 4, arrow=True)
    body += text(60, 400, "return stroke:", 13, "#ffffff", "bold")
    body += text(60, 418, "bright, ground to cloud", 13, "#ffffff")
    body += text(60, 336, "stepped leader (faint)", 13, GOLD, "bold")
    steps = [
        ("1 Charging", "Graupel and ice crystals collide with supercooled water in the mixed-phase zone. Light crystals carry + up, heavy graupel carries - down.", GOLD),
        ("2 Stepped leader", "A faint negative channel steps down about 50 m at a time. Breakdown needs about 3 million V/m.", ICE),
        ("3 Return stroke", "Leader meets a streamer; about 30,000 A surges up at about 1/3 the speed of light. This is the flash you see. Dart leaders add more strokes (3-4 per flash).", WARM),
        ("4 Thunder", "The channel heats to about 50,000 F in microseconds; the air expands explosively. Flash-to-bang: about 3 s per km, 5 s per mile.", PURPLE),
    ]
    for i, (a, b, col) in enumerate(steps):
        body += card(610, 100 + i * 105, 460, 98, a, b, col, body_size=13)
    body += card(610, 530, 460, 130, "Safety", "30/30 rule: if the flash-to-bang is 30 s or less (about 6 miles), go inside; wait 30 minutes after the last thunder. Safe: enclosed buildings, hard-topped vehicles. A struck person carries no charge.", RED, body_size=13)
    return canvas(w, h, "Anatomy of a lightning flash", "Charge separation, the leader, the return stroke and thunder.", body)


# ------------------------------------------------------------ winter precipitation profiles


def precip_profiles() -> str:
    w, h = 1100, 670
    body = ""
    cases = [
        ("Snow", "cold all the way down", [(-60, 0), (-45, 0.4), (-55, 1)], ICE),
        ("Sleet", "shallow warm layer aloft, deep cold near ground: refreezes", [(-50, 0), (35, 0.35), (-70, 0.75), (-60, 1)], GREEN),
        ("Freezing rain", "deep warm layer, shallow cold at ground: freezes on contact", [(-50, 0), (75, 0.4), (60, 0.8), (-25, 0.95), (-12, 1)], RED),
        ("Rain", "warm through a deep layer near the ground", [(-45, 0), (-10, 0.3), (55, 0.7), (70, 1)], BLUE),
    ]
    for i, (name, note, pts, col) in enumerate(cases):
        px = 30 + i * 262
        body += rect(px, 100, 250, 330)
        body += text(px + 14, 128, name, 18, col, "bold")
        cx = px + 125
        top, bot = 150, 400
        body += line(cx, top, cx, bot, ICE, 2, dash="6 6")
        body += text(cx, top - 4, "0 C", 13, ICE, "bold", "middle")
        body += line(px + 14, bot, px + 236, bot, "#4b7a4b", 5)
        d = "M " + " L ".join(f"{cx + x} {top + t * (bot - top)}" for x, t in pts)
        body += path(d, col, 4)
        body += text(px + 18, top + 8, "cloud", 13, MUTED)
        body += text(px + 18, bot + 22, "ground", 13, MUTED)
        body += para(px + 14, 452, note, 28, 13, TEXT)
    body += card(30, 510, 510, 110, "Rime vs glaze", "Rime: white, opaque, feathery ice from tiny droplets freezing instantly (makes graupel). Glaze: clear, smooth ice from larger drops spreading before they freeze (freezing rain).", GOLD, body_size=13)
    body += card(560, 510, 510, 110, "Graupel, sleet, hail", "Graupel: soft white rimed snow, 2-5 mm. Sleet: hard clear refrozen rain, up to 5 mm. Hail: layered ice 5 mm or more, only from thunderstorm updrafts.", COLD, body_size=13)
    return canvas(w, h, "What reaches the ground: temperature profiles", "Temperature (curve) against height; the 0 C line decides everything.", body)


# ------------------------------------------------------------ hail sizes


def hail_sizes() -> str:
    w, h = 1100, 620
    body = rect(30, 100, 1040, 300)
    items = [("Pea", 0.25), ("Penny", 0.75), ("Quarter", 1.0), ("Golf ball", 1.75), ("Hen egg", 2.0), ("Tennis ball", 2.5), ("Baseball", 2.75), ("Softball", 4.5)]
    sc = 40
    x = 56
    base = 330
    for name, d in items:
        r = d * sc / 2
        body += circle(x + r, base - r, r, ICE, stroke="#ffffff", stroke_width=2, opacity=0.85)
        body += text(x + r, base + 22, name, 14, TEXT, "bold", "middle")
        body += text(x + r, base + 42, f'{d:.2f} in', 13, MUTED, anchor="middle")
        x += d * sc + 36
    body += line(30, base, 1070, base, MUTED, 1)
    body += text(46, 128, "Drawn to scale (40 px per inch). Severe = 1 in (quarter) or larger. Significant severe = 2 in or larger.", 14, GOLD, "bold")
    body += card(30, 420, 340, 170, "Updraft needed", "Pea: about 10 m/s (20 mph). Golf ball: about 29 m/s (65 mph). Softball: 45 m/s (100 mph) or more. Supercells' broad, rotating updrafts grow the biggest stones.", WARM, body_size=13)
    body += card(390, 420, 340, 170, "How it grows", "Embryo (graupel) collects supercooled water, mostly -10 to -30 C. Wet growth: clear ice. Dry growth: milky ice. Energy of impact grows about with D to the 4th power.", ICE, body_size=13)
    body += card(750, 420, 320, 170, "Records and places", "U.S. record: 8.0 in, Vivian, SD, 2010 (1.94 lb). Hail Alley: CO, NE, WY. Cheyenne, WY has the most hail days of any North American city (about 9-10 a year).", GOLD, body_size=13)
    return canvas(w, h, "Hail sizes", "Compared with familiar objects, drawn to scale.", body)


# ------------------------------------------------------------ microburst and damage patterns


def microburst() -> str:
    w, h = 1100, 680
    body = rect(30, 100, 700, 360, fill="#12253f", stroke=PANEL_EDGE)
    body += _cloud(380, 140, 260, 90, "#7d8fa8", 0.95)
    for dx in (-40, 0, 40):
        body += line(380 + dx, 235, 380 + dx, 380, WARM, 4, arrow=True)
    body += line(60, 420, 700, 420, "#4b7a4b", 6)
    for sx, ex in ((370, 90), (390, 670)):
        body += path(f"M {sx} 395 Q {(sx + ex) / 2} 410 {ex} 395", COLD, 4, arrow=True)
    body += text(380, 440, "outflow spreads in all directions", 13, COLD, "bold", "middle")
    body += path("M 70 270 L 250 300 L 380 350 L 510 300 L 690 270", GOLD, 3, dash="8 6")
    body += text(80, 255, "aircraft on approach", 13, GOLD, "bold")
    for x, lab in ((130, "headwind"), (380, "downdraft"), (630, "tailwind")):
        body += text(x, 330, lab, 14, TEXT, "bold", "middle")
    body += text(130, 348, "extra lift", 13, MUTED, anchor="middle")
    body += text(630, 348, "sudden loss of lift", 13, MUTED, anchor="middle")
    body += text(46, 128, "Microburst: under 4 km across; winds up to 100+ mph for 2-5 minutes", 14, GOLD, "bold")
    body += card(750, 100, 320, 170, "Microburst vs macroburst", "Micro: under 4 km, 2-5 min of damaging wind. Macro: 4 km or more, 5-30 min, up to about 130 mph. Wet ones carry heavy rain; dry ones show only virga.", COLD, body_size=13)
    body += card(750, 290, 320, 170, "Driving forces", "Precipitation loading, evaporative cooling (biggest), and melting of hail. Virga is a warning sign. Heat burst: dry downdraft warming by compression.", WARM, body_size=13)
    body += rect(30, 480, 510, 180)
    body += text(46, 508, "Straight-line wind damage: diverges", 15, GOLD, "bold")
    cx, cy = 285, 590
    for a in range(0, 360, 40):
        r1, r2 = 16, 62
        x1, y1 = cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a)) * 0.8
        x2, y2 = cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a)) * 0.8
        body += line(x1, y1, x2, y2, ICE, 3, arrow=True)
    body += rect(560, 480, 510, 180)
    body += text(576, 508, "Tornado damage: converges and swirls", 15, GOLD, "bold")
    cx = 815
    for a in range(0, 360, 40):
        r2, r1 = 16, 62
        a2 = a + 40
        x1, y1 = cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a)) * 0.8
        x2, y2 = cx + r2 * math.cos(math.radians(a2)), cy + r2 * math.sin(math.radians(a2)) * 0.8
        body += line(x1, y1, x2, y2, RED, 3, arrow=True)
    return canvas(w, h, "Downbursts and damage patterns", "How a microburst hits an aircraft, and how surveyors tell wind from a tornado.", body)


# ------------------------------------------------------------ EF scale


def ef_scale() -> str:
    w, h = 1100, 690
    body = rect(30, 100, 1040, 420)
    heads = [("Rating", 46), ("EF (3-s gust)", 130), ("Old F scale", 290), ("Typical damage", 440)]
    for hd, x in heads:
        body += text(x, 130, hd, 15, GOLD, "bold")
    rows = [
        ("EF0", "65-85 mph", "40-72 mph", "Shingles, siding, gutters, branches", ICE),
        ("EF1", "86-110 mph", "73-112 mph", "Roofs stripped, mobile homes overturned", GREEN),
        ("EF2", "111-135 mph", "113-157 mph", "Roofs off well-built houses, large trees snapped", GOLD),
        ("EF3", "136-165 mph", "158-206 mph", "Whole stories of houses destroyed, trains overturned", WARM),
        ("EF4", "166-200 mph", "207-260 mph", "Well-built houses leveled, cars thrown", RED),
        ("EF5", "over 200 mph", "261-318 mph", "Strong frame homes swept away, steel-reinforced concrete badly damaged", PURPLE),
    ]
    for i, (a, b, c, d, col) in enumerate(rows):
        y = 150 + i * 60
        body += rect(40, y, 80, 46, fill=col, stroke=col, rx=8, opacity=0.8)
        body += text(80, y + 31, a, 20, "#0c1a2e", "bold", "middle")
        body += text(130, y + 30, b, 16, TEXT, "bold")
        body += text(290, y + 30, c, 15, MUTED)
        body += para(440, y + 22, d, 80, 14, TEXT)
    body += card(30, 540, 330, 130, "Rated by damage", "28 damage indicators with degrees of damage; the highest supported rating wins. Winds are estimated, not measured. EF-U if there is nothing to damage.", COLD, body_size=13)
    body += card(380, 540, 330, 130, "Since Feb. 1, 2007", "EF replaced the F scale (1971, Fujita) because F ignored construction quality and overstated winds. No F6 was ever assigned.", GOLD, body_size=13)
    body += card(730, 540, 340, 130, "Statistics", "About 1,200 a year in the U.S.; 75-80% EF0-EF1; EF4-EF5 are 1-2% but about 2/3 of deaths. Peak: May, 3-9 p.m., moving SW to NE.", RED, body_size=13)
    return canvas(w, h, "The Enhanced Fujita scale", "From damage to estimated wind: EF0 through EF5.", body)


INFOGRAPHICS_UNIT4: dict[str, tuple[str, Callable[[], str]]] = {
    "storm_life_cycle": ("The three stages of an air-mass thunderstorm and the main storm types by shear.", storm_life_cycle),
    "supercell_plan": ("A supercell in plan view with mesocyclone, RFD, FFD and hook echo, plus LP, classic and HP types.", supercell_plan),
    "lightning_flash": ("Charge structure and the steps of a cloud-to-ground lightning flash.", lightning_flash),
    "precip_profiles": ("Temperature profiles that produce snow, sleet, freezing rain and rain.", precip_profiles),
    "hail_sizes": ("Hail sizes compared with familiar objects, drawn to scale.", hail_sizes),
    "microburst": ("A microburst and aircraft encounter, with straight-line versus tornado damage patterns.", microburst),
    "ef_scale": ("The EF scale with wind ranges, old F ranges and typical damage.", ef_scale),
}
