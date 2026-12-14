"""Infographics for Unit 5 (Tropical, Winter & Long-Lived Weather): what a
tropical cyclone needs and where they form, hurricane structure, the
Saffir-Simpson scale, storm surge, lake-effect snow, winter numbers (wind
chill, blizzard, ice, snow ratio) and heat and drought numbers. Same
deterministic SVG helpers as infographics.py; values are standard NOAA / NWS.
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
    RED,
    TEXT,
    WARM,
    canvas,
    card,
    circle,
    line,
    rect,
    text,
)

# ------------------------------------------------------------ formation conditions and basins


def tc_conditions() -> str:
    w, h = 1100, 740
    body = ""
    conds = [
        ("Warm ocean", "26.5 C (80 F) or warmer through about 50 m", WARM),
        ("Unstable air", "deep convection can build", RED),
        ("Moist mid-levels", "dry air at 3-6 km chokes the storm", LEAF),
        ("Low shear", "under about 10 m/s (20 kt), 850 to 200 hPa", COLD),
        ("Coriolis", "at least about 5 degrees from the equator", PURPLE),
        ("Seed disturbance", "tropical wave, old front, monsoon trough", GOLD),
        ("Upper divergence", "outflow aloft lets surface pressure fall", ICE),
    ]
    body += text(32, 108, "All seven are needed together", 16, GOLD, "bold")
    for i, (a, b, col) in enumerate(conds):
        x = 30 + (i % 4) * 262
        y = 124 + (i // 4) * 112
        body += card(x, y, 250, 100, a, b, col, body_size=13)
    x, y = 30 + 3 * 262, 124 + 112
    body += card(x, y, 250, 100, "Where", "Mostly 5 to 20 degrees latitude. None cross the equator.", BLUE, body_size=13)
    body += rect(30, 360, 1040, 340, fill=PANEL, stroke=PANEL_EDGE)
    heads = [("Basin", 46), ("Name", 330), ("Season", 470), ("Peak", 640), ("Warning center", 830)]
    for hd, x in heads:
        body += text(x, 390, hd, 15, GOLD, "bold")
    rows = [
        ("North Atlantic", "Hurricane", "Jun 1 - Nov 30", "about Sep 10", "NHC Miami"),
        ("E. North Pacific", "Hurricane", "May 15 - Nov 30", "late Aug", "NHC Miami"),
        ("Central N. Pacific", "Hurricane", "Jun 1 - Nov 30", "Aug - Sep", "CPHC Honolulu"),
        ("W. North Pacific", "Typhoon", "year-round", "Aug - Sep", "JMA Tokyo"),
        ("North Indian", "Cyclone", "year-round", "May, Oct - Nov", "IMD New Delhi"),
        ("SW Indian", "Cyclone", "Nov 15 - Apr 30", "Jan - Mar", "Meteo-France"),
        ("Australia / S. Pacific", "Cyclone", "Nov 1 - Apr 30", "Feb - Mar", "BoM / Fiji"),
    ]
    for i, r in enumerate(rows):
        y = 424 + i * 36
        body += line(46, y - 22, 1054, y - 22, PANEL_EDGE, 1)
        for (hd, x), v in zip(heads, r, strict=True):
            body += text(x, y, v, 14, TEXT, "bold" if x == 46 else "normal")
    body += text(46, 690, "Same storm, different name by basin. Western N. Pacific is the busiest (about 1/3 of 80-90 storms a year); the S. Atlantic almost never has one.", 13, MUTED)
    return canvas(w, h, "What a tropical cyclone needs, and where they form", "Seven ingredients, and the names, seasons and warning centers by basin.", body)


# ------------------------------------------------------------ hurricane structure


def hurricane_structure() -> str:
    w, h = 1100, 700
    body = rect(30, 100, 720, 560, fill="#12253f", stroke=PANEL_EDGE)
    sea = 560
    body += f'<rect x="31" y="{sea}" width="718" height="99" fill="{COLD}" opacity="0.3"/>'
    cx = 390
    body += f'<polygon points="{cx - 70},{sea} {cx - 45},{sea} {cx - 120},230 {cx - 175},230" fill="{CLOUD}" opacity="0.92"/>'
    body += f'<polygon points="{cx + 45},{sea} {cx + 70},{sea} {cx + 175},230 {cx + 120},230" fill="{CLOUD}" opacity="0.92"/>'
    body += f'<polygon points="{cx - 175},230 {cx - 330},215 {cx - 330},200 {cx - 120},200" fill="{CLOUD}" opacity="0.5"/>'
    body += f'<polygon points="{cx + 175},230 {cx + 330},215 {cx + 330},200 {cx + 120},200" fill="{CLOUD}" opacity="0.5"/>'
    for sx in (-290, 290):
        body += rect(cx + sx - 40, 420, 80, 140, fill=CLOUD, stroke="none", rx=14, opacity=0.6)
    body += line(cx - 100, 190, cx - 300, 175, WARM, 3, arrow=True)
    body += line(cx + 100, 190, cx + 300, 175, WARM, 3, arrow=True)
    body += text(cx, 160, "outflow aloft (clockwise, 12-16 km)", 14, WARM, "bold", "middle")
    body += line(60, 545, cx - 75, 520, LEAF, 3, arrow=True)
    body += line(720, 545, cx + 75, 520, LEAF, 3, arrow=True)
    body += text(60, 592, "inflow: lowest 1-2 km, picks up heat and moisture", 13, LEAF, "bold")
    body += line(cx, 260, cx, 440, GOLD, 3, arrow=True)
    body += text(cx, 505, "EYE", 18, GOLD, "bold", "middle")
    body += text(cx, 525, "sinking, warm, clear", 13, TEXT, anchor="middle")
    body += text(cx - 135, 340, "EYEWALL", 16, GOLD, "bold", "end")
    body += text(cx + 135, 340, "EYEWALL", 16, GOLD, "bold")
    body += text(cx - 290, 410, "rainband", 13, TEXT, "bold", "middle")
    body += text(cx + 290, 410, "rainband", 13, TEXT, "bold", "middle")
    body += card(770, 100, 300, 150, "Eye and eyewall", "Eye usually 30-65 km wide; lowest pressure, light wind. The eyewall has the strongest wind and heaviest rain; it slopes outward like a stadium.", GOLD, body_size=13)
    body += card(770, 265, 300, 130, "Right side", "In the Northern Hemisphere the right side (relative to motion) has the strongest wind, highest surge and most tornadoes.", RED, body_size=13)
    body += card(770, 410, 300, 130, "Eyewall replacement", "An outer eyewall chokes off the inner one; wind dips, then the storm broadens and can re-strengthen.", PURPLE, body_size=13)
    body += card(770, 555, 300, 105, "Warm core", "Warmest above the eye; low strongest at the surface, an anticyclone aloft.", WARM, body_size=13)
    return canvas(w, h, "Cross-section of a mature hurricane", "Air spirals in near the sea, rises in the eyewall and fans out at the top.", body)


# ------------------------------------------------------------ Saffir-Simpson


def saffir_simpson() -> str:
    w, h = 1100, 700
    body = rect(30, 100, 1040, 420)
    rows = [
        ("Tropical storm", "34-63 kt", "39-73 mph", 39, 73, ICE),
        ("Category 1", "64-82 kt", "74-95 mph", 74, 95, GREEN),
        ("Category 2", "83-95 kt", "96-110 mph", 96, 110, GOLD),
        ("Category 3 (major)", "96-112 kt", "111-129 mph", 111, 129, WARM),
        ("Category 4 (major)", "113-136 kt", "130-156 mph", 130, 156, RED),
        ("Category 5 (major)", "137 kt or more", "157 mph or more", 157, 190, PURPLE),
    ]
    for hd, x in (("Category", 46), ("Knots", 230), ("Wind (1-min sustained)", 330)):
        body += text(x, 130, hd, 15, GOLD, "bold")
    for i, (a, k, m, lo, hi, col) in enumerate(rows):
        y = 150 + i * 60
        body += text(46, y + 32, a, 16, TEXT, "bold")
        body += text(230, y + 32, k, 14, MUTED)
        body += rect(330 + (lo - 30) * 3.6, y + 8, (hi - lo) * 3.6 + 8, 40, fill=col, stroke=col, rx=8, opacity=0.8)
        body += text(330 + (hi - 30) * 3.6 + 24, y + 34, m, 15, TEXT, "bold")
    body += card(30, 540, 510, 130, "Wind only", "Since 2010 the scale uses 1-minute sustained wind only. Pressure and surge ranges were dropped. A Category 1 can kill more than a Category 4 if it floods. There is no Category 6.", RED, body_size=13)
    body += card(560, 540, 510, 130, "Hurricane threshold", "64 kt = 74 mph = 119 km/h. 1 kt = 1.151 mph = 1.852 km/h. U.S. agencies use a 1-minute average; most others use 10 minutes (about 0.88-0.93 times as large).", GOLD, body_size=13)
    return canvas(w, h, "The Saffir-Simpson Hurricane Wind Scale", "Categories 1 to 5 by sustained wind; major hurricanes are Category 3 and up.", body)


# ------------------------------------------------------------ storm surge


def storm_surge() -> str:
    w, h = 1100, 700
    body = rect(30, 100, 700, 560, fill="#12253f", stroke=PANEL_EDGE)
    sc = 32  # px per ft
    base = 590  # mean sea level
    body += f'<rect x="50" y="{base - 10 * sc}" width="480" height="{10 * sc}" fill="{BLUE}" opacity="0.45"/>'
    body += f'<rect x="50" y="{base}" width="480" height="60" fill="{COLD}" opacity="0.3"/>'
    body += f'<polygon points="380,{base - 4 * sc} 710,{base - 4 * sc} 710,{base + 60} 380,{base + 60}" fill="#6b5a3e"/>'
    body += f'<rect x="460" y="{base - 4 * sc - 70}" width="90" height="70" fill="{CLOUD}" opacity="0.9"/>'
    body += f'<polygon points="450,{base - 4 * sc - 70} 505,{base - 4 * sc - 105} 560,{base - 4 * sc - 70}" fill="{WARM}"/>'
    body += line(50, base, 700, base, MUTED, 2, dash="8 6")
    body += text(56, base - 8, "mean sea level (0 ft)", 13, MUTED)
    body += line(50, base - 2 * sc, 380, base - 2 * sc, ICE, 2, dash="4 4")
    body += text(56, base - 2 * sc - 6, "high tide +2 ft", 13, ICE, "bold")
    body += line(50, base - 10 * sc, 700, base - 10 * sc, GOLD, 2, dash="4 4")
    body += text(540, base - 10 * sc - 8, "storm tide +10 ft", 13, GOLD, "bold")
    body += line(620, base - 10 * sc, 620, base - 4 * sc, RED, 3, arrow=True)
    body += text(632, base - 7 * sc + 4, "6 ft inundation", 14, RED, "bold")
    body += line(300, base - 2 * sc, 300, base - 10 * sc, WARM, 3, arrow=True)
    body += text(314, base - 6 * sc + 4, "surge 8 ft", 14, WARM, "bold")
    body += text(500, base + 40, "ground 4 ft", 13, TEXT, "bold")
    body += card(750, 100, 320, 140, "Storm tide", "Storm tide = surge + astronomical tide. Inundation = storm tide - ground elevation. Here 8 + 2 = 10 ft; 10 - 4 = 6 ft.", GOLD, body_size=13)
    body += card(750, 255, 320, 140, "Pressure part", "About 1 cm of rise per hPa of pressure drop (63 hPa is about 2 ft). Wind pushing water ashore supplies most of the surge.", BLUE, body_size=13)
    body += card(750, 410, 320, 120, "Raises surge", "Strong, large storm; perpendicular approach; right side of track; shallow shelf; bays; high tide.", WARM, body_size=13)
    body += card(750, 545, 320, 115, "Deaths", "Surge: about half of U.S. deaths; rain floods about a quarter. 'Run from water, hide from wind.'", RED, body_size=13)
    return canvas(w, h, "Storm surge, storm tide and inundation", "Worked example: 8 ft surge at a 2 ft high tide, house on 4 ft ground.", body)


# ------------------------------------------------------------ lake effect


def lake_effect() -> str:
    w, h = 1100, 680
    body = rect(30, 100, 700, 560, fill="#12253f", stroke=PANEL_EDGE)
    body += f'<ellipse cx="260" cy="380" rx="170" ry="110" fill="{BLUE}" opacity="0.5"/>'
    body += text(260, 385, "LAKE (unfrozen, 8 C)", 15, TEXT, "bold", "middle")
    for i in range(5):
        y = 300 + i * 40
        body += line(50, y, 150, y, ICE, 3, arrow=True)
    body += text(50, 290, "cold dry air, 850 hPa: -12 C", 13, ICE, "bold")
    body += '<rect x="440" y="320" width="270" height="130" fill="#4b7a4b" opacity="0.35"/>'
    for i in range(7):
        x = 470 + i * 34
        body += circle(x, 365 + (i % 2) * 14, 16, CLOUD, opacity=0.9)
    body += text(575, 470, "snowbelt: downwind shore", 14, GOLD, "bold", "middle")
    for i in range(8):
        body += line(470 + i * 30, 395, 460 + i * 30, 440, ICE, 2)
    body += text(60, 640, "Long axis along the wind = long fetch = intense single bands (Buffalo, Tug Hill).", 13, MUTED)
    body += card(750, 100, 320, 150, "The rule", "Lake surface minus 850 hPa temperature of 13 C or more. Example: 8 - (-12) = 20 C: yes. With -3 C aloft, 11 C: weak.", GOLD, body_size=13)
    body += card(750, 265, 320, 130, "Other needs", "Fetch of about 100 km or more; steady wind direction (under about 30 degrees of shear); open water.", COLD, body_size=13)
    body += card(750, 410, 320, 120, "When", "Late Oct to Feb, peaking in late fall when lakes are warm. Ice shuts it off; shallow Erie freezes first.", WARM, body_size=13)
    body += card(750, 545, 320, 115, "Pitfall", "Warmer lake or colder air: more snow. Warmer air or ice cover: less.", RED, body_size=13)
    return canvas(w, h, "How lake-effect snow works", "Cold air over a warm lake becomes unstable; land friction and hills squeeze out the snow.", body)


# ------------------------------------------------------------ winter numbers


def winter_numbers() -> str:
    w, h = 1100, 700
    body = rect(30, 100, 560, 390)
    body += text(46, 130, "Wind chill (F)", 17, GOLD, "bold")
    speeds = [5, 10, 20, 30, 40, 60]
    temps = [(30, [25, 21, 17, 15, 13, 10]), (20, [13, 9, 4, 1, -1, -4]), (10, [1, -4, -9, -12, -15, -19]), (0, [-11, -16, -22, -26, -29, -33]), (-10, [-22, -28, -35, -39, -43, -48]), (-20, [-34, -41, -48, -53, -57, -62])]
    body += text(46, 164, "air temp", 13, MUTED)
    for j, s in enumerate(speeds):
        body += text(150 + j * 74, 164, f"{s} mph", 13, MUTED, "bold")
    for i, (t, vals) in enumerate(temps):
        y = 200 + i * 44
        body += text(46, y, f"{t} F", 15, TEXT, "bold")
        for j, v in enumerate(vals):
            col = ICE if v > -10 else (COLD if v > -30 else (PURPLE if v > -45 else RED))
            body += rect(144 + j * 74, y - 22, 66, 32, fill=col, stroke="none", rx=6, opacity=0.35)
            body += text(177 + j * 74, y, str(v), 15, TEXT, "bold", "middle")
    body += text(46, 470, "WC = 35.74 + 0.6215T - 35.75 V^0.16 + 0.4275 T V^0.16 (T in F, V in mph)", 13, MUTED)
    body += card(610, 100, 460, 120, "Blizzard", "Wind 35 mph or more (sustained or frequent gusts) AND visibility under 1/4 mile in falling or blowing snow for 3 hours or more. Snow amount and temperature are not part of it.", COLD, body_size=13)
    body += card(610, 235, 460, 120, "Ice storm", "Freezing rain: warm layer aloft, shallow cold layer at the surface. Warning around 1/4 in of ice; 1/2 to 1 in brings down trees and poles.", PURPLE, body_size=13)
    body += card(610, 370, 460, 120, "Snow-to-liquid ratio", "Depth = liquid x ratio. Average about 12-13:1; wet snow 5-8:1; cold fluffy snow 15-30:1. 0.8 in liquid: 8 in at 10:1, 12 in at 15:1.", ICE, body_size=13)
    body += card(30, 510, 510, 160, "Nor'easter and bomb", "Cold low off the East Coast fed by the Gulf Stream; NE winds ashore. Bomb: fall of 24 hPa in 24 h at 60 N, scaled by sin(latitude): about 17.8 hPa at 40 N.", WARM, body_size=13)
    body += card(560, 510, 510, 160, "Alerts", "Winter Storm Watch / Warning; Winter Weather Advisory; Blizzard, Ice Storm and Snow Squall Warnings. Since Oct 2024: Extreme Cold Watch / Warning and Cold Weather Advisory replaced Wind Chill alerts.", GREEN, body_size=13)
    return canvas(w, h, "Winter storm numbers", "Wind chill table, and the thresholds that define blizzards, ice storms and snow depth.", body)


# ------------------------------------------------------------ heat and drought


def heat_drought() -> str:
    w, h = 1100, 700
    body = rect(30, 100, 600, 400)
    body += text(46, 130, "Heat index (F) = temperature + humidity", 17, GOLD, "bold")
    rhs = [40, 50, 60, 70, 80, 90]
    rows = [(80, [80, 81, 82, 83, 84, 86]), (88, [88, 91, 95, 100, 106, 113]), (92, [94, 99, 105, 112, 121, 131]), (96, [101, 108, 116, 126, 138, 138]), (100, [109, 118, 129, 138, 138, 138]), (104, [119, 131, 138, 138, 138, 138])]
    body += text(46, 164, "air temp", 13, MUTED)
    for j, r_ in enumerate(rhs):
        body += text(160 + j * 74, 164, f"{r_}% RH", 13, MUTED, "bold")
    for i, (t, vals) in enumerate(rows):
        y = 204 + i * 48
        body += text(46, y, f"{t} F", 15, TEXT, "bold")
        for j, v in enumerate(vals):
            col = GREEN if v < 90 else (GOLD if v < 103 else (WARM if v < 125 else RED))
            body += rect(154 + j * 74, y - 24, 66, 34, fill=col, stroke="none", rx=6, opacity=0.4)
            body += text(187 + j * 74, y, ">137" if v == 138 else str(v), 15, TEXT, "bold", "middle")
    ly = 482
    xs = [46, 176, 336, 468]
    for k, (lab, col) in enumerate((("Caution 80-90", GREEN), ("Ext. caution 90-103", GOLD), ("Danger 103-124", WARM), ("Ext. danger 125+", RED))):
        body += rect(xs[k], ly - 14, 14, 14, fill=col, stroke="none", rx=3)
        body += text(xs[k] + 20, ly - 2, lab, 13, TEXT)
    body += rect(650, 100, 420, 400, fill=PANEL, stroke=PANEL_EDGE)
    body += text(666, 130, "U.S. Drought Monitor", 17, GOLD, "bold")
    ds = [("D0", "Abnormally dry", "21st-30th pct", "#e8d27a"), ("D1", "Moderate", "11th-20th", "#f5b86b"), ("D2", "Severe", "6th-10th", "#f08a4b"), ("D3", "Extreme", "3rd-5th", RED), ("D4", "Exceptional", "0-2nd", "#8e1b2a")]
    for i, (a, b, c, col) in enumerate(ds):
        y = 150 + i * 62
        body += rect(666, y, 70, 48, fill=col, stroke="none", rx=8)
        body += text(701, y + 32, a, 20, "#0c1a2e" if i < 3 else "#ffffff", "bold", "middle")
        body += text(750, y + 22, b, 16, TEXT, "bold")
        body += text(750, y + 42, c, 13, MUTED)
    body += text(666, 480, "Palmer: 0 normal; -4 or below extreme drought.", 13, MUTED)
    body += card(30, 520, 340, 150, "Drought types", "Meteorological (rain), agricultural (soil), hydrological (streams, reservoirs, lags), socioeconomic. Flash drought: weeks.", GOLD, body_size=13)
    body += card(390, 520, 340, 150, "Heat illness", "Cramps; exhaustion (cool clammy skin, nausea); heatstroke (103 F or more, confusion): call 911, cool the body, no fluids by mouth.", RED, body_size=13)
    body += card(750, 520, 320, 150, "Fire weather", "Red Flag Warning: strong wind, low humidity, dry fuels. Watch is 12-72 h ahead; criteria are local.", WARM, body_size=13)
    return canvas(w, h, "Heat index, drought categories and heat illness", "How hot it feels, how dry it is, and what to do about it.", body)


INFOGRAPHICS_UNIT5: dict[str, tuple[str, Callable[[], str]]] = {
    "tc_conditions": ("The seven formation ingredients of a tropical cyclone and the basin names, seasons and warning centers.", tc_conditions),
    "hurricane_structure": ("Cross-section of a mature hurricane: eye, eyewall, rainbands, inflow and outflow.", hurricane_structure),
    "saffir_simpson": ("The Saffir-Simpson scale in knots and mph.", saffir_simpson),
    "storm_surge": ("Storm surge, storm tide and inundation worked example.", storm_surge),
    "lake_effect": ("How lake-effect snow forms and the 13 C temperature-difference rule.", lake_effect),
    "winter_numbers": ("Wind chill table plus blizzard, ice storm and snow-ratio thresholds.", winter_numbers),
    "heat_drought": ("Heat index table, Drought Monitor categories and heat illness.", heat_drought),
}
