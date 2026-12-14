"""Infographics for Unit 6 (Test Day): hazards by storm type, the alert
system, protective actions, the closed-list historic hurricanes, the other
historic events, and the pitfalls and format of tournament questions. Same
deterministic SVG helpers as infographics.py; values are standard NOAA / NWS.
"""

from collections.abc import Callable

from app.content.meteorology.svg import (
    BLUE,
    COLD,
    GOLD,
    GREEN,
    ICE,
    LEAF,
    MUTED,
    PANEL_EDGE,
    PURPLE,
    RED,
    TEXT,
    WARM,
    canvas,
    card,
    rect,
    text,
)

DARK = "#0b1a2a"


def _table(x: int, y: int, heads: list[tuple[str, int]], rows: list[tuple[str, ...]], step: int, w: int) -> str:
    """A simple ruled table: heads are (label, x) pairs."""
    out = ""
    for hd, hx in heads:
        out += text(hx, y, hd, 15, GOLD, "bold")
    for i, r in enumerate(rows):
        ry = y + 32 + i * step
        out += f'<line x1="{x}" y1="{ry - 22}" x2="{x + w}" y2="{ry - 22}" stroke="{PANEL_EDGE}" stroke-width="1"/>'
        for j, ((_, hx), v) in enumerate(zip(heads, r, strict=True)):
            out += text(hx, ry, v, 14, TEXT, "bold" if j == 0 else "normal")
    return out


# ------------------------------------------------------------ hazards by storm type


def hazard_matrix() -> str:
    w, h = 1100, 740
    body = rect(24, 96, 1052, 470)
    heads = [("Storm type", 46), ("Leading cause of death", 250), ("Key NWS product", 640)]
    rows = [
        ("Severe thunderstorm", "Lightning, flash floods, falling trees", "Watch (SPC), warning (local office)"),
        ("Tornado", "Flying debris, collapse (mobile homes)", "Watch, warning, tornado emergency"),
        ("Derecho / downburst", "Falling trees on homes and cars", "Severe tstorm warning, destructive tag"),
        ("Hurricane", "Storm surge, inland flooding, rip currents", "Hurricane / surge watch and warning (NHC)"),
        ("Blizzard, nor'easter", "Crashes, exposure, overexertion", "Blizzard and winter storm warnings"),
        ("Lake-effect, snow squall", "Highway crashes in whiteouts", "Lake effect snow, snow squall warnings"),
        ("Ice storm", "Crashes, falls, CO and cold in outages", "Ice storm warning"),
        ("Flash flood", "Driving into flooded roads", "Watch, warning, flash flood emergency"),
        ("Heat wave", "Heatstroke (top long-term killer)", "Extreme heat watch and warning, advisory"),
        ("Extreme cold", "Hypothermia", "Extreme cold warning, cold advisory"),
        ("Dust storm (haboob)", "Zero-visibility highway crashes", "Dust storm warning"),
    ]
    body += _table(46, 128, heads, rows, 38, 1010)
    body += card(24, 586, 520, 120, "Tornado", "Tens to hundreds of meters wide, minutes long. A rotating supercell updraft makes it. Rated by damage on the EF scale. No calm center.", RED, width_chars=62, body_size=14)
    body += card(556, 586, 520, 120, "Hurricane", "Hundreds of km wide, days to weeks long. A warm-core ocean cyclone driven by latent heat. Rated by wind on Saffir-Simpson. The eye is calm.", BLUE, width_chars=62, body_size=14)
    return canvas(w, h, "What kills in each storm, and what warns of it", "Each hazard has its own killer, so each has its own protective action.", body)


# ------------------------------------------------------------ alert system


def alert_ladder() -> str:
    w, h = 1100, 800
    body = text(32, 106, "The alert ladder", 17, GOLD, "bold")
    steps = [
        ("Outlook", "Days ahead: a hazard may develop.", ICE),
        ("Watch", "Conditions are favorable. Get ready.", GOLD),
        ("Warning", "It is happening or imminent. Act now.", WARM),
        ("Emergency", "Rare. Confirmed and catastrophic.", RED),
    ]
    for i, (a, b, col) in enumerate(steps):
        body += card(30 + i * 262, 120, 250, 100, a, b, col, width_chars=30, body_size=14)
    body += text(32, 262, "SPC convective outlook categories", 17, GOLD, "bold")
    cats = [
        ("TSTM", "general storms", "#c8f0c0"),
        ("MRGL 1", "isolated severe", "#3f9b5c"),
        ("SLGT 2", "scattered severe", "#f2d03b"),
        ("ENH 3", "numerous severe", "#f39c34"),
        ("MDT 4", "widespread|some intense", "#e04b4b"),
        ("HIGH 5", "widespread|long-lived intense", "#d63fd6"),
    ]
    for i, (a, b, col) in enumerate(cats):
        x = 30 + i * 175
        body += rect(x, 280, 165, 84, fill=col, stroke=PANEL_EDGE)
        body += text(x + 12, 308, a, 17, DARK, "bold")
        for j, part in enumerate(b.split("|")):
            body += text(x + 12, 332 + j * 18, part, 13, DARK)
    body += text(32, 404, "Who issues what", 17, GOLD, "bold")
    who = [
        ("SPC (Norman, OK)", "Convective outlooks, mesoscale discussions, tornado and severe tstorm watches"),
        ("NHC / CPHC", "Tropical outlooks, advisories, cone, hurricane and surge watches and warnings"),
        ("Local office (WFO)", "All short-fused warnings, plus winter, heat, flood watches and advisories"),
        ("WPC", "Surface maps, excessive rainfall outlooks, winter weather outlooks"),
        ("CPC", "6-10 and 8-14 day outlooks, seasonal and drought outlooks, ENSO"),
    ]
    for i, (a, b) in enumerate(who):
        y = 440 + i * 34
        body += text(46, y, a, 14, GOLD, "bold")
        body += text(250, y, b, 14, TEXT)
    body += rect(24, 616, 1052, 150)
    body += text(46, 644, "Warning criteria to know", 16, GOLD, "bold")
    crit = [
        "Severe thunderstorm: hail 1 in or larger and/or gusts 58 mph (50 kt) or more.",
        "Tornado: reported by spotters or shown by radar. Lightning alone never makes a storm severe.",
        "Hurricane warning: winds 74 mph or more, about 36 h ahead (watch 48 h). Blizzard: 35 mph, under 1/4 mi, 3 h.",
        "Alert channels: NOAA Weather Radio (SAME), phone WEA alerts, sirens, broadcast media. A heat index is not an alert.",
    ]
    for i, c in enumerate(crit):
        body += text(46, 672 + i * 26, c, 14, TEXT)
    return canvas(w, h, "The alert system", "Outlook, watch, warning, emergency; who issues each; and how risky each SPC category is.", body)


# ------------------------------------------------------------ protective actions


def safe_actions() -> str:
    w, h = 1100, 800
    body = ""
    acts = [
        ("Tornado", "Lowest floor, interior room, no windows, head covered. Leave mobile homes and cars. Never use an overpass.", RED),
        ("Hurricane", "Run from water, hide from wind. Evacuate for surge when told to, and leave early.", BLUE),
        ("Flash flood", "Higher ground. Turn Around, Don't Drown. Never drive into floodwater.", COLD),
        ("Lightning", "Go indoors at the first thunder. Wait 30 minutes after the last. Hard-topped car or building only.", GOLD),
        ("Blizzard", "Stay off roads. If stranded, stay with the car, run the engine about 10 min an hour, exhaust clear.", ICE),
        ("Heat", "Water, shade, air conditioning. Check on neighbors. Never leave a child or pet in a parked car.", WARM),
    ]
    body += text(32, 106, "Do this", 17, GOLD, "bold")
    for i, (a, b, col) in enumerate(acts):
        x = 24 + (i % 3) * 354
        y = 120 + (i // 3) * 170
        body += card(x, y, 342, 158, a, b, col, width_chars=40, body_size=14)
    body += text(32, 478, "How deep is too deep? Moving water", 17, GOLD, "bold")
    depths = [("6 in", "knocks an adult down", 150, COLD), ("12 in", "floats most cars", 300, BLUE), ("24 in", "carries SUVs and trucks", 600, PURPLE)]
    for i, (a, b, bw, col) in enumerate(depths):
        y = 496 + i * 38
        body += rect(30, y, bw, 28, fill=col, stroke=PANEL_EDGE, rx=6)
        body += text(40, y + 20, a, 15, DARK if col == COLD else TEXT, "bold")
        body += text(40 + bw + 14, y + 20, b, 14, TEXT)
    body += rect(24, 626, 1052, 140)
    body += text(46, 654, "Myths to reject", 16, GOLD, "bold")
    myths = [
        "Opening windows equalizes pressure (no: it wastes time). Overpasses are safe (no: they funnel wind).",
        "Rubber tires protect you from lightning (no: the metal body does). Lying flat is safe (no: go indoors).",
        "The calm eye means it is over (no: the back eyewall follows). A Category 1 is not a big deal (no: water kills).",
        "A tornado watch means one was seen (no: that is a warning).",
    ]
    for i, m in enumerate(myths):
        body += text(46, 682 + i * 24, m, 14, TEXT)
    return canvas(w, h, "What to do, and what not to believe", "The protective action follows from the hazard.", body)


# ------------------------------------------------------------ historic hurricanes


def hist_hurricanes() -> str:
    w, h = 1100, 760
    body = rect(24, 96, 1052, 560)
    heads = [("Storm", 46), ("Landfall", 190), ("Where", 400), ("Lesson", 600)]
    rows = [
        ("Galveston 1900", "Cat 4, about 8,000 dead", "Galveston, Texas", "15 ft surge, no warning, then a seawall"),
        ("Andrew 1992", "Cat 5, 165 mph, 922 hPa", "Homestead, Florida", "Small, intense; led to stronger codes"),
        ("Katrina 2005", "Cat 3 landfall, Cat 5 peak", "Buras, Louisiana", "28 ft surge record; levee failures"),
        ("Sandy 2012", "Post-tropical, 80 mph", "Brigantine, New Jersey", "Huge; blocking turned it left; NYC surge"),
        ("Ida 2021", "Cat 4, 150 mph", "Port Fourchon, Louisiana", "Remnants flooded NYC: 3.15 in in 1 h"),
        ("Ian 2022", "Cat 4, 150 mph", "Cayo Costa, Florida", "10-15 ft surge; slow; inland floods"),
        ("Hilary 2023", "Tropical storm", "Baja California", "First SoCal tropical watches"),
        ("Helene 2024", "Cat 4, 140 mph", "Perry, Florida", "Inland flood in the Appalachians"),
        ("Erin 2025", "Cat 5 at sea, no landfall", "Off Cape Hatteras", "Extreme RI; surf and rip currents"),
        ("Melissa 2025", "Cat 5, about 185 mph", "SW Jamaica", "Ties strongest landfall on record"),
    ]
    body += _table(46, 128, heads, rows, 46, 1010)
    body += text(46, 690, "Wind is 1-minute sustained; pressure is minimum central. Death tolls differ by source. Know the process, not the digits.", 13, MUTED)
    body += text(46, 712, "Not on the list but often tested: Patricia 2015 (872 hPa), Harvey 2017 (60.58 in rain), Maria, Michael, Florence, Dorian.", 13, MUTED)
    return canvas(w, h, "The ten closed-list hurricanes", "What each one is famous for.", body)


# ------------------------------------------------------------ other historic events


def hist_events() -> str:
    w, h = 1100, 780
    body = ""
    ev = [
        ("1888", "Blizzard of 1888", "Nor'easter, 40-50 in of snow, drifts to 40-50 ft, 400+ dead. NYC moved wires underground.", ICE),
        ("1930s", "Dust Bowl", "Drought plus deep plowing and bare soil. Black Sunday, 1935. Fixes: Soil Conservation Service, shelterbelts.", WARM),
        ("1974", "Super Outbreak", "148 tornadoes in 13 states, April 3-4. Xenia F5. Led to wider NOAA Weather Radio.", RED),
        ("1993", "Great Flood", "Saturated soils, blocking ridge and trough, MCSs trained all summer. Over 1,000 levees failed.", BLUE),
        ("1993", "Storm of the Century", "March 12-14. About 960 hPa, snow from Alabama to Maine, surge in Florida. Forecast days ahead.", PURPLE),
        ("2011", "April outbreaks", "April 25-28: about 360 tornadoes, 324 deaths, four EF5s on the 27th. Dixie Alley.", GOLD),
    ]
    for i, (yr, a, b, col) in enumerate(ev):
        x = 24 + (i % 3) * 354
        y = 100 + (i // 3) * 212
        body += card(x, y, 342, 200, f"{yr}  {a}", b, col, width_chars=40, body_size=14)
    body += rect(24, 536, 1052, 214)
    body += text(46, 564, "How to attack a data question", 16, GOLD, "bold")
    tips = [
        "1. Name the product: best-track map, cone, surge map, SPC reports, rainfall map, Drought Monitor, sounding.",
        "2. Read the units: knots to mph is x 1.15; 29.92 inHg is 1013 hPa; check UTC versus local time.",
        "3. Name the process: rapid intensification, stalling, recurvature, blocking, training storms.",
        "4. Connect it to the hazard: surge right of track, rain from slow motion, flooding from terrain.",
    ]
    for i, t in enumerate(tips):
        body += text(46, 596 + i * 32, t, 14, TEXT)
    return canvas(w, h, "Six historic events that are not hurricanes", "Cause, scale and lasting consequence.", body)


# ------------------------------------------------------------ pitfalls and test format


def pitfalls_exam() -> str:
    w, h = 1100, 820
    body = ""
    pits = [
        ("Watch is not warning", "Watch: favorable. Warning: happening or imminent.", GOLD),
        ("Saffir-Simpson is wind only", "It says nothing about surge, rain or size.", BLUE),
        ("Velocity shows toward/away", "Cross-beam wind reads near zero. Rotation is a couplet.", RED),
        ("Shear: help and harm", "It organizes supercells but tears hurricanes apart.", PURPLE),
        ("Severe has a definition", "1 in hail, 58 mph gusts or a tornado. Not lightning.", WARM),
        ("Sleet vs freezing rain", "Depth of the cold layer at the surface decides.", ICE),
        ("100-year flood", "A 1 percent chance each year; about 26 percent in 30 years.", COLD),
        ("Windows do nothing", "Opening them wastes time. Go to shelter.", GREEN),
    ]
    for i, (a, b, col) in enumerate(pits):
        x = 24 + (i % 2) * 532
        y = 100 + (i // 2) * 96
        body += card(x, y, 520, 86, a, b, col, body_size=14)
    body += text(32, 514, "What an archive question looks like (1,965 Div B questions)", 17, GOLD, "bold")
    bars = [("Free response", 50, GOLD), ("Multiple choice", 37, BLUE), ("True-false", 8, LEAF), ("Select all", 4, PURPLE), ("Numeric", 1, WARM)]
    for i, (a, pct, col) in enumerate(bars):
        y = 536 + i * 34
        body += text(46, y + 19, a, 14, TEXT)
        body += rect(200, y, pct * 12, 26, fill=col, stroke=PANEL_EDGE, rx=5)
        body += text(200 + pct * 12 + 10, y + 19, f"{pct}%", 14, TEXT, "bold")
    body += text(32, 730, "Most common answers: cumulonimbus, cold front, infrared, hail, freezing rain.", 14, TEXT)
    body += text(32, 756, "Explanations earn the most points: say what happens, why, and what it means for people.", 14, TEXT)
    body += text(32, 782, "At least half of a 2027 test rests on data displays: images, maps, graphs and soundings.", 14, TEXT)
    return canvas(w, h, "Pitfalls and how tournaments ask", "Eight traps that cost points, and the shape of the question bank.", body)


INFOGRAPHICS_UNIT6: dict[str, tuple[str, Callable[[], str]]] = {
    "hazard_matrix": ("Leading cause of death and key NWS product for each storm type.", hazard_matrix),
    "alert_ladder": ("Outlook, watch, warning, emergency; SPC categories; who issues what; warning criteria.", alert_ladder),
    "safe_actions": ("Protective actions, floodwater depths and safety myths.", safe_actions),
    "hist_hurricanes": ("The ten closed-list hurricanes and what each teaches.", hist_hurricanes),
    "hist_events": ("Blizzard of 1888, Dust Bowl, 1974 and 2011 tornado outbreaks, 1993 flood and storm.", hist_events),
    "pitfalls_exam": ("Eight common pitfalls and the shape of the tournament question bank.", pitfalls_exam),
}
