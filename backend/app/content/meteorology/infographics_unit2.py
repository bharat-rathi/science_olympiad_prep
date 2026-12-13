"""Infographics for Unit 2 (Observing & Forecasting): observing platforms,
radar beam geometry, the dBZ scale, velocity patterns, dual-pol, radar
signatures, satellite channels and orbits, the station model, hodographs and
the numerical-prediction pipeline. Same deterministic SVG helpers as
infographics.py; numbers are standard NOAA / NWS values.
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

# ------------------------------------------------------------ observing platforms


def observing_platforms() -> str:
    w, h = 1100, 640
    items = [
        ("ASOS / AWOS", "Temperature, dew point, wind, pressure, visibility, sky and precipitation at ~900 airports; reports in METAR code. Limit: stations are far apart, so small storms slip between.", GOLD),
        ("Mesonet", "Same variables on a dense regional network (Oklahoma Mesonet: ~120 sites), every few minutes. Catches gust fronts and drylines. Limit: regional only.", LEAF),
        ("Radiosonde", "Balloon: pressure, temperature, humidity; winds from its drift (rawinsonde). Launched 00 and 12 UTC at ~90 U.S. sites. Limit: only twice a day.", COLD),
        ("Buoys", "Air and sea temperature, wind, pressure and waves over open water. Track hurricanes and nor'easters at sea. Limit: fixed points.", ICE),
        ("Aircraft", "Airliners report temperature and wind; Hurricane Hunters fly into storms and drop dropsondes. Limit: not continuous.", WARM),
        ("Doppler radar", "Precipitation intensity, motion toward or away from the radar, and particle type, every few minutes. Limit: the beam overshoots low levels far away.", RED),
        ("Satellites", "Visible, infrared and water-vapor imagery over oceans and continents; first to spot tropical storms. Limit: mostly sees cloud tops.", PURPLE),
        ("Storm spotters", "SKYWARN volunteers report tornadoes, hail size, wind damage and flooding: ground truth. Limit: darkness, rain and terrain.", GREEN),
    ]
    body = ""
    for i, (name, note, color) in enumerate(items):
        x = 30 + (i % 4) * 262
        y = 100 + (i // 4) * 215
        body += card(x, y, 250, 200, name, note, color, width_chars=31, body_size=13)
    body += rect(30, 540, 1040, 56, fill=PANEL, stroke=PANEL_EDGE)
    body += text(48, 564, "In situ = touches the air it measures (thermometer, radiosonde, buoy).  Remote = measures from a distance.", 14, TEXT, "bold")
    body += text(48, 584, "Active remote sensors send energy and time the echo (radar, lidar, wind profiler); passive ones record energy already there (satellite imagers).", 13, MUTED)
    return canvas(w, h, "Who observes the weather?", "Eight platforms, what each measures, and what each cannot see.", body)


# ------------------------------------------------------------ radar beam geometry


def radar_beam() -> str:
    w, h = 1100, 640
    x0, y0, cw, ch = 100, 110, 600, 400
    rmax, zmax = 250.0, 8.0

    def px(r: float) -> float:
        return x0 + r / rmax * cw

    def py(z: float) -> float:
        return y0 + ch - z / zmax * ch

    body = rect(x0 - 50, y0 - 30, cw + 80, ch + 100, fill=PANEL, stroke=PANEL_EDGE)
    for z in range(0, 9, 2):
        body += line(x0, py(z), x0 + cw, py(z), PANEL_EDGE, 1)
        body += text(x0 - 8, py(z) + 5, f"{z} km", 13, MUTED, anchor="end")
    for r in range(0, 251, 50):
        body += line(px(r), y0, px(r), y0 + ch, PANEL_EDGE, 1)
        body += text(px(r), y0 + ch + 22, str(r), 13, MUTED, anchor="middle")
    body += text(x0 + cw / 2, y0 + ch + 46, "distance from the radar (km)", 14, MUTED, anchor="middle")
    body += f'<rect x="{x0}" y="{py(1.0):.1f}" width="{cw}" height="{py(0) - py(1.0):.1f}" fill="{RED}" opacity="0.22"/>'
    body += text(px(112), py(0.5) + 5, "lowest 1 km: where tornado circulations live", 13, "#ff9d9d", "bold")
    for theta, color in [(0.5, GOLD), (1.3, LEAF), (2.4, COLD)]:
        pts = []
        for r in range(0, 251, 2):
            hh = r * math.sin(math.radians(theta)) + r * r / (2 * 4 / 3 * 6371)
            if hh > zmax:
                break
            pts.append((px(r), py(hh)))
        body += path("M " + " L ".join(f"{a:.1f} {b:.1f}" for a, b in pts), color, 4)
        body += text(pts[-1][0] - 8, pts[-1][1] - 10, f"{theta} deg tilt", 13, color, "bold", "end")
    for r, label in [(100, "~1.5 km"), (150, "~2.6 km"), (200, "~4 km")]:
        hh = r * math.sin(math.radians(0.5)) + r * r / (2 * 4 / 3 * 6371)
        body += circle(px(r), py(hh), 6, WARM)
        body += text(px(r) + 4, py(hh) - 12, label, 13, WARM, "bold", "middle")
    rx = 740
    body += card(rx, 110, 330, 150, "Beam height", "h = r sin(angle) + r squared / (2 x 4/3 x 6371 km). The beam goes nearly straight while Earth curves away.", GOLD, body_size=13)
    body += card(rx, 280, 330, 120, "Overshooting", "Far from the radar even the 0.5 degree beam is 2-4 km up, so hooks and low-level rotation are missed.", RED, body_size=13)
    body += card(rx, 420, 330, 150, "Cone of silence, blockage, AP", "Nothing is scanned right overhead; hills cast wedge shadows; a super-refracted beam hits the ground (AP).", COLD, body_size=13)
    return canvas(w, h, "How high is the radar beam?", "NEXRAD lowest tilt (0.5 degrees) versus higher tilts, standard atmosphere.", body)


# ------------------------------------------------------------ dBZ scale


def dbz_scale() -> str:
    w, h = 1100, 540
    bands = [
        ("<15", "#7a8fa6", "clear-air echoes, drizzle"),
        ("15-30", "#3fae5a", "light rain, moderate snow"),
        ("30-40", "#e5d03a", "moderate rain"),
        ("40-50", "#ff9a2e", "heavy rain; storm cores"),
        ("50-60", "#e03a3a", "very heavy rain, small hail"),
        ("60-65", "#c026a3", "hail likely"),
        ("65+", "#f4f0ff", "large hail almost certain"),
    ]
    body = ""
    bw = 140
    for i, (rng, color, note) in enumerate(bands):
        x = 40 + i * (bw + 8)
        body += rect(x, 110, bw, 90, fill=color, stroke=PANEL_EDGE, rx=8)
        body += text(x + bw / 2, 165, f"{rng} dBZ", 20, "#10151f" if color in ("#e5d03a", "#f4f0ff", "#ff9a2e") else "#ffffff", "bold", "middle")
        body += para(x + 6, 232, note, 18, 14, TEXT)
    body += card(40, 330, 330, 150, "What dBZ means", "Z = sum of (drop diameter)^6. dBZ = 10 log10(Z). Every +10 dBZ is 10 times the returned power; +3 dBZ is about double.", GOLD, body_size=14)
    body += card(390, 330, 330, 150, "Size beats number", "One 6 mm drop returns as much as 64 drops of 3 mm (2^6 = 64). A few big hailstones dominate the echo, and wet particles return ~5x more than ice of the same size.", COLD, body_size=14)
    body += card(740, 330, 320, 150, "Worked example", "A 60 dBZ core inside 30 dBZ rain: difference 30 dB = 10^3 = 1,000 times the power, mostly from large hail, not 1,000 times more water.", RED, body_size=14)
    return canvas(w, h, "The reflectivity (dBZ) scale", "Colors follow the NWS table; the numbers matter more than the shades.", body)


# ------------------------------------------------------------ velocity patterns


def _radar_icon(x: float, y: float) -> str:
    return circle(x, y, 12, GOLD) + text(x, y + 32, "radar", 13, GOLD, "bold", "middle")


def velocity_patterns() -> str:
    w, h = 1100, 690
    body = ""
    gc, rc = "#3fd07a", "#ff5a5a"
    panels = [(30, 100, "Rotation (couplet)"), (560, 100, "Divergence"), (30, 380, "Convergence"), (560, 380, "Wind direction")]
    for x, y, title in panels:
        body += rect(x, y, 510, 265, fill=PANEL, stroke=PANEL_EDGE)
        body += text(x + 14, y + 26, title, 18, GOLD, "bold")
    # Rotation: radar at bottom, blobs side by side at same range.
    x, y = 30, 100
    body += _radar_icon(x + 255, y + 222)
    body += circle(x + 215, y + 110, 34, gc) + circle(x + 295, y + 110, 34, rc)
    body += text(x + 215, y + 116, "in", 15, "#10151f", "bold", "middle") + text(x + 295, y + 116, "out", 15, "#10151f", "bold", "middle")
    body += path(f"M {x + 215} {y + 62} C {x + 230} {y + 40}, {x + 280} {y + 40}, {x + 295} {y + 62}", MUTED, 3, arrow=True)
    body += para(x + 14, y + 190, "Inbound on the left, outbound on the right (seen from the radar) = cyclonic rotation. Tight = TVS.", 24, 13, TEXT)
    # Divergence: along the beam.
    x, y = 560, 100
    body += _radar_icon(x + 255, y + 232)
    body += circle(x + 255, y + 175, 30, gc) + circle(x + 255, y + 90, 30, rc)
    body += text(x + 255, y + 181, "in", 15, "#10151f", "bold", "middle") + text(x + 255, y + 96, "out", 15, "#10151f", "bold", "middle")
    body += line(x + 300, y + 132, x + 300, y + 190, MUTED, 3, arrow=True) + line(x + 300, y + 132, x + 300, y + 70, MUTED, 3, arrow=True)
    body += para(x + 330, y + 120, "Near = inbound, far = outbound: air spreading apart (downburst)", 22, 13, TEXT)
    # Convergence.
    x, y = 30, 380
    body += _radar_icon(x + 255, y + 232)
    body += circle(x + 255, y + 175, 30, rc) + circle(x + 255, y + 90, 30, gc)
    body += text(x + 255, y + 181, "out", 15, "#10151f", "bold", "middle") + text(x + 255, y + 96, "in", 15, "#10151f", "bold", "middle")
    body += line(x + 300, y + 190, x + 300, y + 148, MUTED, 3, arrow=True) + line(x + 300, y + 70, x + 300, y + 112, MUTED, 3, arrow=True)
    body += para(x + 330, y + 120, "Near = outbound, far = inbound: air coming together (gust front, inflow)", 22, 13, TEXT)
    # Wind direction near the radar.
    x, y = 560, 380
    cx, cy, r = x + 190, y + 180, 82
    k = r * 0.7071
    body += f'<path d="M {cx - k:.1f} {cy - k:.1f} A {r} {r} 0 0 0 {cx + k:.1f} {cy + k:.1f} Z" fill="{gc}" opacity="0.8"/>'
    body += f'<path d="M {cx - k:.1f} {cy - k:.1f} A {r} {r} 0 0 1 {cx + k:.1f} {cy + k:.1f} Z" fill="{rc}" opacity="0.8"/>'
    body += line(cx - k - 12, cy - k - 12, cx + k + 12, cy + k + 12, "#ffffff", 2, "6 4")
    body += circle(cx, cy, 7, GOLD)
    body += line(cx - 70, cy + 70, cx + 70, cy - 70, "#10151f", 4, arrow=True)
    body += text(cx + 96, cy - 62, "wind", 13, TEXT, "bold")
    body += text(x + 14, y + 52, "green side = wind toward the radar", 13, gc)
    body += text(x + 14, y + 72, "red side = wind away from the radar", 13, rc)
    body += para(x + 330, y + 120, "Wind blows from green toward red. The zero line (dashed) is perpendicular to the wind.", 22, 13, TEXT)
    return canvas(w, h, "Reading Doppler velocity", "Green = toward the radar, red = away. Velocity shows only the part of the wind along the beam.", body)


# ------------------------------------------------------------ dual-pol


def dualpol_table() -> str:
    w, h = 1100, 600
    cols = ["Target", "Reflectivity", "ZDR (dB)", "CC (0-1)", "KDP (deg/km)"]
    rows = [
        ("Heavy rain", ["high", "+0.5 to +4 (big drops are flat)", "above 0.97", "high (1-5): best rain-rate tool"], BLUE),
        ("Hail", ["60+ dBZ", "near 0 (tumbling = round)", "0.80-0.95, lower", "near 0 for dry hail"], WARM),
        ("Dry snow", ["low to moderate", "near 0 to slightly +", "above 0.97", "near 0"], ICE),
        ("Tornado debris", ["small high spot", "near 0", "below ~0.8", "not computed"], RED),
        ("Birds / insects", ["low", "very high, noisy", "below ~0.7", "not computed"], LEAF),
    ]
    widths = [190, 190, 250, 190, 220]
    xs = [30]
    for wd in widths[:-1]:
        xs.append(xs[-1] + wd + 6)
    body = ""
    for x, wd, c in zip(xs, widths, cols, strict=True):
        body += rect(x, 100, wd, 44, fill=PANEL_EDGE, stroke=PANEL_EDGE, rx=6)
        body += text(x + wd / 2, 128, c, 16, GOLD, "bold", "middle")
    for i, (name, vals, color) in enumerate(rows):
        y = 152 + i * 62
        body += rect(xs[0], y, widths[0], 54, fill=PANEL, stroke=color, stroke_width=2, rx=6)
        body += text(xs[0] + widths[0] / 2, y + 33, name, 16, color, "bold", "middle")
        for x, wd, v in zip(xs[1:], widths[1:], vals, strict=True):
            body += rect(x, y, wd, 54, fill=PANEL, stroke=PANEL_EDGE, rx=6)
            body += para(x + 8, y + 22, v, int(wd / 7.2), 13, TEXT)
    body += rect(30, 478, 1040, 92, fill=PANEL, stroke=PANEL_EDGE)
    body += text(46, 504, "Hail:  high Z + ZDR near 0 + lowered CC.     Heavy rain:  high Z + high ZDR + CC near 1 + high KDP.", 15, TEXT, "bold")
    body += text(46, 530, "Debris:  low CC (below ~0.8) right under a velocity couplet = tornado debris signature (TDS).", 15, "#ff9d9d", "bold")
    body += text(46, 556, "Winter: a ring of lowered CC and raised ZDR marks the melting layer (where snow turns to rain).", 14, MUTED)
    return canvas(w, h, "Dual-polarization cheat sheet", "Horizontal and vertical pulses tell size, shape and type -- not just how much.", body)


# ------------------------------------------------------------ radar signatures


def radar_signatures() -> str:
    w, h = 1100, 640
    body = rect(30, 100, 600, 500, fill=PANEL, stroke=PANEL_EDGE)
    body += text(46, 128, "Reflectivity, plan view (supercell)", 17, GOLD, "bold")
    cx, cy = 290, 330
    for rx_, ry_, color in [(210, 120, "#3fae5a"), (150, 85, "#e5d03a"), (95, 55, "#e03a3a"), (45, 28, "#c026a3")]:
        body += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx_}" ry="{ry_}" fill="{color}" opacity="0.9" transform="rotate(-20 {cx} {cy})"/>'
    # Hook on the southwest (lower left) flank.
    body += path(f"M {cx - 70} {cy + 60} C {cx - 130} {cy + 100}, {cx - 170} {cy + 130}, {cx - 150} {cy + 170}", "#e03a3a", 18)
    body += circle(cx - 150, cy + 172, 12, "#f4f0ff")
    body += f'<path d="M {cx - 115} {cy + 62} L {cx - 80} {cy + 120} L {cx - 60} {cy + 70} Z" fill="{PANEL}" opacity="0.95"/>'
    body += text(cx - 130, cy + 176, "hook + debris ball", 14, "#f4f0ff", "bold")
    body += text(60, cy + 100, "inflow notch", 14, TEXT, "bold")
    body += line(150, cy + 96, cx - 125, cy + 92, MUTED, 1.5, arrow=True)
    # Hail spike pointing away from the radar (radar at the left).
    body += path(f"M {cx + 90} {cy - 20} L {cx + 250} {cy - 50}", "#c9b8ff", 6)
    body += text(cx + 255, cy - 66, "three-body spike (large hail)", 14, "#c9b8ff", "bold", "end")
    body += circle(60, 160, 10, GOLD) + text(78, 165, "radar to the west", 13, GOLD)
    body += text(46, 585, "Hook on the right-rear (usually southwest) flank; debris ball and TDS at its tip.", 13, MUTED)
    # Cross-section: BWER.
    body += rect(650, 100, 420, 500, fill=PANEL, stroke=PANEL_EDGE)
    body += text(666, 128, "Cross-section: weak echo region", 17, GOLD, "bold")
    bx, by = 680, 520
    body += f'<polygon points="{bx},{by} {bx + 360},{by} {bx + 360},{by - 330} {bx + 200},{by - 330} {bx + 40},{by - 200}" fill="#3fae5a" opacity="0.9"/>'
    body += f'<polygon points="{bx + 90},{by} {bx + 340},{by} {bx + 340},{by - 280} {bx + 210},{by - 280} {bx + 120},{by - 190}" fill="#e5d03a" opacity="0.9"/>'
    body += f'<polygon points="{bx + 220},{by - 90} {bx + 320},{by - 90} {bx + 320},{by - 250} {bx + 240},{by - 250}" fill="#e03a3a" opacity="0.95"/>'
    body += f'<polygon points="{bx},{by} {bx + 120},{by} {bx + 120},{by - 130} {bx + 40},{by - 200} {bx + 10},{by - 100}" fill="{BLUE}" opacity="0.0"/>'
    body += f'<path d="M {bx + 90} {by} L {bx + 90} {by - 170} Q {bx + 150} {by - 230} {bx + 215} {by - 150} L {bx + 215} {by} Z" fill="#0f2742" stroke="#ffffff" stroke-width="2" stroke-dasharray="6 4"/>'
    body += text(bx + 152, by - 80, "BWER", 16, "#ffffff", "bold", "middle")
    body += text(bx + 152, by - 60, "(vault)", 13, "#ffffff", "normal", "middle")
    body += para(bx - 4, by + 24, "The updraft is so strong that no precipitation forms inside it; hail grows in the curtain around it.", 56, 13, TEXT)
    return canvas(w, h, "Radar signatures of severe storms", "Hook echo, inflow notch, debris ball, hail spike and the bounded weak echo region.", body)


# ------------------------------------------------------------ satellite


def satellite_channels() -> str:
    w, h = 1100, 640
    body = ""
    chan = [
        ("VISIBLE  (~0.6 um)", "Reflected sunlight. Daytime only. Bright = thick cloud or snow. Best for texture: cumulus towers, overshooting tops, shadows, outflow boundaries.", GOLD),
        ("INFRARED  (~10-12 um)", "Emitted heat, shown as temperature. Day and night. White = cold = HIGH tops. Thin cirrus can look as white as a storm; fog is hard to see.", RED),
        ("WATER VAPOR  (~6-7 um)", "Moisture in the middle and upper air, even with no clouds. White = moist, dark = dry. Shows jets, troughs, dry slots, atmospheric rivers.", ICE),
    ]
    for i, (name, note, color) in enumerate(chan):
        body += card(30, 100 + i * 150, 560, 140, name, note, color, body_size=14)
    body += rect(30, 556, 560, 50, fill=PANEL, stroke=PANEL_EDGE)
    body += text(46, 586, "Storm check: bright on visible AND cold on infrared = a deep storm.", 15, GOLD, "bold")
    # Orbits.
    cx, cy = 840, 330
    body += circle(cx, cy, 170, "none", stroke=PURPLE, stroke_width=2).replace('fill="none"', 'fill="none" stroke-dasharray="8 6"')
    body += circle(cx, cy, 90, "none", stroke=COLD, stroke_width=2).replace('fill="none"', 'fill="none" stroke-dasharray="8 6"')
    body += circle(cx, cy, 62, BLUE)
    body += text(cx, cy + 5, "Earth", 15, "#ffffff", "bold", "middle")
    body += circle(cx + 170, cy, 11, PURPLE) + text(cx + 158, cy - 20, "GEO", 15, PURPLE, "bold", "end")
    body += circle(cx, cy - 90, 9, COLD) + text(cx + 16, cy - 95, "polar (LEO)", 14, COLD, "bold")
    body += para(620, 100, "Geostationary: 35,786 km up, over the equator, stays over one spot. GOES: full disk every 10 min, 5 min over the U.S., 1 min sectors. Poor view past 60-70 degrees latitude.", 62, 13, PURPLE)
    body += para(620, 558, "Polar orbit: ~800-850 km, ~14 passes a day, whole globe twice a day, finer detail (JPSS, Terra, Aqua). Not to scale.", 54, 13, COLD)
    return canvas(w, h, "Satellite channels and orbits", "Each channel answers a different question; each orbit trades a steady view for a close one.", body)


# ------------------------------------------------------------ station model


def station_model() -> str:
    w, h = 1100, 640
    body = rect(30, 100, 640, 500, fill=PANEL, stroke=PANEL_EDGE)
    cx, cy = 350, 350
    body += circle(cx, cy, 28, TEXT, stroke="#ffffff", stroke_width=2)
    # Wind from the NW: shaft up-left, two full barbs on the clockwise side.
    ex, ey = cx - 85, cy - 85
    body += line(cx - 20, cy - 20, ex, ey, "#ffffff", 3)
    ux, uy = -0.7071, -0.7071
    rx_, ry_ = -uy, ux  # clockwise perpendicular on screen
    for d in (0, 16):
        sx, sy = ex + (cx - ex) * d / 120, ey + (cy - ey) * d / 120
        bx = sx + (rx_ * 0.9 + ux * 0.45) * 26
        by = sy + (ry_ * 0.9 + uy * 0.45) * 26
        body += line(sx, sy, bx, by, "#ffffff", 3)
    left = [(cx - 52, cy - 36, "34", "temperature (F)"), (cx - 52, cy + 46, "32", "dew point (F)"), (cx - 46, cy + 6, "* *", "present weather")]
    right = [(cx + 50, cy - 36, "147", "sea-level pressure code"), (cx + 50, cy + 6, "+28", "3-hour pressure change"), (cx + 50, cy + 46, "0.45", "precipitation (inches)")]
    for vx, vy, val, label in left:
        body += text(vx, vy, val, 24, GOLD, "bold", "end")
        body += text(46, vy - 4, label, 13, TEXT)
        body += line(176, vy - 8, vx - 44, vy - 8, MUTED, 1)
    for vx, vy, val, label in right:
        body += text(vx, vy, val, 24, GOLD, "bold")
        body += text(500, vy - 4, label, 13, TEXT)
        body += line(vx + 76, vy - 8, 494, vy - 8, MUTED, 1)
    body += text(60, 150, "wind: from the NW at 20 kt (two full barbs)", 14, TEXT, "bold")
    body += text(cx, cy + 84, "solid circle = overcast (8/8)", 13, MUTED, anchor="middle")
    rx = 700
    body += card(rx, 100, 370, 130, "Pressure code", "147 is below 500: put 10 in front, decimal before the last digit: 1014.7 hPa. 876 is 500 or more: put 9 in front: 987.6 hPa.", GOLD, body_size=13)
    body += card(rx, 245, 370, 110, "Wind barbs", "Shaft points to where the wind comes FROM. Half barb 5 kt, full barb 10, flag 50. Two full barbs = 20 kt.", COLD, body_size=13)
    body += card(rx, 370, 370, 100, "Story", "Cold NW wind, rising pressure, snow, dew point near the temperature: behind a cold front.", LEAF, body_size=13)
    body += rect(rx, 485, 370, 115, fill=PANEL, stroke=PANEL_EDGE)
    for i, (label, barbs) in enumerate([("5 kt", "h"), ("10 kt", "f"), ("25 kt", "ff h"), ("65 kt", "F f h")]):
        ox, oy = rx + 20 + i * 90, 570
        body += line(ox, oy, ox, oy - 60, "#ffffff", 3)
        k = 0
        for ch_ in barbs.replace(" ", ""):
            yy = oy - 60 + k * 11
            if ch_ == "F":
                body += f'<polygon points="{ox},{yy} {ox + 20},{yy} {ox},{yy + 12}" fill="#ffffff"/>'
                k += 1
            elif ch_ == "f":
                body += line(ox, yy, ox + 20, yy - 6, "#ffffff", 3)
                k += 1
            else:
                body += line(ox, yy + 2, ox + 10, yy - 2, "#ffffff", 3)
                k += 1
        body += text(ox - 6, 592, label, 13, TEXT, "bold")
    return canvas(w, h, "Reading a station model", "One observation packed into one symbol (U.S. version: temperatures in F, wind in knots).", body)


# ------------------------------------------------------------ hodographs


def hodographs() -> str:
    w, h = 1100, 640
    body = ""
    panels = [
        (30, "Weak shear", "short and tangled: single-cell (pulse) storms", [(3, 6), (8, 10), (2, 14), (9, 17)], COLD, ["sfc", "", "", "6 km"]),
        (380, "Straight, long", "strong shear: splitting supercells, lines", [(4, 8), (18, 12), (32, 16), (46, 20), (60, 24)], LEAF, ["sfc", "", "", "", "6 km"]),
        (730, "Curved clockwise", "winds veer with height: right-moving supercells", [(0, 10), (14, 14), (30, 10), (50, 0)], RED, ["sfc", "1 km", "3 km", "6 km"]),
    ]
    for x, title, note, pts, color, labels in panels:
        body += rect(x, 100, 340, 420, fill=PANEL, stroke=PANEL_EDGE)
        body += text(x + 14, 128, title, 18, GOLD, "bold")
        body += para(x + 14, 150, note, 40, 13, MUTED)
        ox, oy = x + 150, 400
        sc = 2.6
        for r in (20, 40, 60):
            body += circle(ox, oy, r * sc, "none", stroke=PANEL_EDGE, stroke_width=1.5)
            body += text(ox + r * sc + 2, oy - 4, f"{r} kt", 12, MUTED) if False else ""
        body += line(ox - 160, oy, ox + 170, oy, PANEL_EDGE, 1.5) + line(ox, oy + 120, ox, oy - 190, PANEL_EDGE, 1.5)
        body += text(ox + 4, oy - 194, "N", 13, MUTED) + text(ox + 172, oy + 16, "E", 13, MUTED)
        coords = [(ox + u * sc, oy - v * sc) for u, v in pts]
        body += path("M " + " L ".join(f"{a:.1f} {b:.1f}" for a, b in coords), color, 4)
        for (a, b), lab in zip(coords, labels, strict=True):
            body += circle(a, b, 5, "#ffffff")
            if lab:
                body += text(a - 8, b + 4, lab, 13, TEXT, "bold", "end") if lab == "sfc" else text(a + 8, b - 8, lab, 13, TEXT, "bold")
    body += rect(30, 538, 1040, 70, fill=PANEL, stroke=PANEL_EDGE)
    body += text(46, 562, "Rings every 20 kt. Each point is the wind at one height, drawn as an arrow from the center (direction it blows TOWARD).", 14, TEXT)
    body += text(46, 586, "Bulk shear = distance between two points: sqrt((u2-u1)^2 + (v2-v1)^2). Sfc (0,10) to 6 km (50,0): sqrt(2600) = 51 kt.", 14, GOLD, "bold")
    return canvas(w, h, "Hodographs: three shapes", "The curve of the wind with height tells you which storm type an environment favors.", body)


# ------------------------------------------------------------ NWP pipeline


def nwp_pipeline() -> str:
    w, h = 1100, 670
    steps = [
        ("1  Observe", "radiosondes, satellites, aircraft, radar, buoys, surface stations", COLD),
        ("2  Assimilate", "blend observations with the last forecast to make the starting analysis", LEAF),
        ("3  Integrate", "solve the physics equations forward in small time steps on a 3-D grid", GOLD),
        ("4  Post-process", "maps, meteograms, soundings, MOS statistical guidance", PURPLE),
    ]
    body = ""
    for i, (name, note, color) in enumerate(steps):
        x = 30 + i * 262
        body += card(x, 100, 245, 160, name, note, color, body_size=14)
        if i < 3:
            body += line(x + 247, 180, x + 262, 180, MUTED, 3, arrow=True)
    heads = ["Model", "Spacing", "Runs", "Length", "Best for"]
    rows = [
        ("GFS", "~13 km", "4 / day", "16 days", "global, medium range"),
        ("ECMWF", "~9 km", "4 / day", "10-15 days", "global; top verification"),
        ("NAM", "12 (3 km nest)", "4 / day", "84 h", "regional"),
        ("RAP", "~13 km", "hourly", "~51 h", "short range, updates"),
        ("HRRR", "3 km", "hourly", "18 h", "storms and lines"),
    ]
    xs = [30, 190, 400, 540, 690]
    ws = [150, 200, 130, 140, 380]
    for x, wd, hd in zip(xs, ws, heads, strict=True):
        body += rect(x, 290, wd, 34, fill=PANEL_EDGE, stroke=PANEL_EDGE, rx=4)
        body += text(x + 10, 313, hd, 15, GOLD, "bold")
    for i, row in enumerate(rows):
        y = 330 + i * 40
        for x, wd, v in zip(xs, ws, row, strict=True):
            body += rect(x, y, wd, 34, fill=PANEL, stroke=PANEL_EDGE, rx=4)
            body += text(x + 10, y + 23, v, 14, TEXT, "bold" if x == 30 else "normal")
    body += card(30, 540, 1040, 90, "Why forecasts fail", "Imperfect starting data, chaos (small errors grow; skill fades after ~2 weeks), resolution and parameterization. Cure: compare models, read the ensemble spread, trust the consensus.", RED, body_size=13)
    return canvas(w, h, "From observations to a model forecast", "Numerical weather prediction in four steps, and the main U.S. and European models.", body)


INFOGRAPHICS_UNIT2: dict[str, tuple[str, Callable[[], str]]] = {
    "observing_platforms": ("Eight observing platforms: what each measures and what it cannot see.", observing_platforms),
    "radar_beam": ("How high the NEXRAD beam is at each distance for three tilts.", radar_beam),
    "dbz_scale": ("The reflectivity (dBZ) scale and what each range means.", dbz_scale),
    "velocity_patterns": ("Doppler velocity patterns: rotation, divergence, convergence and wind direction.", velocity_patterns),
    "dualpol_table": ("Dual-polarization cheat sheet: ZDR, CC and KDP for rain, hail, snow and debris.", dualpol_table),
    "radar_signatures": ("Radar signatures: hook echo, inflow notch, debris ball, hail spike and BWER.", radar_signatures),
    "satellite_channels": ("Visible, infrared and water-vapor channels, plus geostationary vs. polar orbits.", satellite_channels),
    "station_model": ("A station model decoded: temperature, dew point, pressure code, tendency, wind barbs and sky cover.", station_model),
    "hodographs": ("Three hodograph shapes and what storm types they favor, with a bulk-shear example.", hodographs),
    "nwp_pipeline": ("The four steps of numerical weather prediction and the main forecast models.", nwp_pipeline),
}
