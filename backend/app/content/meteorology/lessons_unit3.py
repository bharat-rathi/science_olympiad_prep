"""Unit 3 -- What Sets Up Storms: air masses and fronts, mid-latitude
cyclones, jet streams and upper-air charts, oceans / ENSO / atmospheric
rivers / terrain, and severe-weather clouds. Same lesson-chapter format as
lessons_unit1.py. Written in our own words from NOAA / NWS-style facts.
"""

from app.content.meteorology.svg import BLUE, COLD, GOLD, GREEN, ICE, PURPLE, RED, WARM

UNIT3 = [
    # ------------------------------------------------------------------ 7
    {
        "unit": 3,
        "name": "Meteorology: Air Masses & Fronts",
        "description": "The six air-mass types and their source regions, how fronts form, what changes when each front passes, and drylines, outflow boundaries and squall lines.",
        "goals": [
            "Name each air mass from its two-letter code and describe its weather.",
            "Tell a cold front from a warm, stationary or occluded front.",
            "Work out which front passed a station from changes in temperature, wind, pressure and dew point.",
            "Describe the dryline, outflow boundary and squall line.",
        ],
        "sections": [
            {
                "heading": "Air masses",
                "body": (
                    "An AIR MASS is a huge body of air, often 1,000 km or more across, whose temperature and moisture are "
                    "fairly uniform sideways. It gets those traits from its SOURCE REGION, a broad flat area where air sits "
                    "for days. The code has two parts: a lowercase letter for moisture (c = continental, dry; m = maritime, "
                    "moist) and a capital letter for temperature (A arctic, P polar, T tropical, E equatorial).\n\n"
                    "• cA: extremely cold and dry, from the Arctic basin and Greenland.\n"
                    "• cP: cold and dry, from northern Canada; the winter cold wave.\n"
                    "• mP: cool and moist, from the North Pacific or North Atlantic.\n"
                    "• mT: warm and humid, from the Gulf of Mexico and subtropical oceans; the fuel for most severe storms.\n"
                    "• cT: hot and dry, from Mexico and the desert Southwest in summer.\n"
                    "• mE: very warm and very humid, over equatorial oceans.\n\n"
                    "Air masses MODIFY as they move. Cold cP air crossing the warm Great Lakes picks up heat and moisture "
                    "and becomes cPk ('k' for colder than the surface), producing lake-effect snow. Warm mT air sliding over "
                    "cold water or snow cools from below and produces advection fog. Air also tends to be stable when it is "
                    "cooled from below (cP in winter) and unstable when heated from below (cT in summer, cP over lakes)."
                ),
                "infographic": "air_mass_table",
            },
            {
                "heading": "Fronts",
                "body": (
                    "A FRONT is the boundary between two air masses of different density. Names come from which air mass is "
                    "advancing:\n\n"
                    "• COLD FRONT: cold air pushes under warm air. Steep slope (about 1:50 to 1:100), fast (25-35 mph), a narrow "
                    "band of heavy showers and thunderstorms, then clearing and colder air. Blue line with triangles.\n"
                    "• WARM FRONT: warm air glides up over a retreating wedge of cold air. Gentle slope (about 1:200), slower "
                    "(10-20 mph), wide area of steady rain or snow with cirrus, then altostratus and nimbostratus. Red line with "
                    "half circles.\n"
                    "• STATIONARY FRONT: neither air mass advances; long spells of cloud and rain. Alternating blue triangles "
                    "and red half circles on opposite sides.\n"
                    "• OCCLUDED FRONT: the faster cold front catches the warm front and lifts the warm air off the ground. "
                    "Purple line with triangles and half circles on the same side. The cold-type occlusion is more common in "
                    "the central U.S.\n\n"
                    "Who passes? Use the station's changes. After a cold front: temperature and dew point drop, pressure jumps "
                    "up, wind shifts to the west or northwest and gusts. After a warm front: temperature and dew point rise, "
                    "pressure stops falling, wind turns from the east or southeast to the south or southwest.\n\n"
                    "Worked example: a station reads 52 F, wind SE, pressure falling, steady rain. Three hours later: 68 F, "
                    "wind S, pressure steady, clearing. The temperature rose and the wind veered clockwise, so a WARM front "
                    "passed. If the second reading had been 38 F with a NW wind and rising pressure, it would be a cold front."
                ),
                "infographic": "fronts",
            },
            {
                "heading": "Boundaries that are not classic fronts",
                "body": (
                    "• DRYLINE: the edge between moist mT air from the Gulf (east) and dry cT air from the desert (west) on "
                    "the southern Plains. Dew points fall 10 to 20 F or more in a few miles, but the temperature may barely "
                    "change. It is the classic spring trigger for supercells, and it mixes eastward each afternoon and "
                    "retreats at night.\n"
                    "• OUTFLOW BOUNDARY (gust front): the edge of the cold air a thunderstorm pushes out. Winds shift and gust, "
                    "temperature falls, and new storms can form along it. A shelf or roll cloud may mark it.\n"
                    "• SQUALL LINE: a long line of thunderstorms, often along or ahead of a cold front, with a gust front at "
                    "its leading edge.\n"
                    "• BACKDOOR FRONT: a cold front that arrives from the northeast or east (New England and the mid-Atlantic) "
                    "instead of the northwest.\n"
                    "• SHEAR LINE: a narrow line where the wind direction changes abruptly.\n\n"
                    "FRONTOGENESIS is the strengthening of a temperature contrast (usually where winds converge and squeeze "
                    "air masses together); FRONTOLYSIS is its weakening. Fronts also tilt over warmer air, so a surface "
                    "front sits ahead of the weather you see aloft."
                ),
            },
        ],
        "word_bank": [
            ("Air mass", "A large body of air with fairly uniform temperature and moisture."),
            ("Source region", "A broad flat area where air sits long enough to take on its traits."),
            ("Modification", "Change in an air mass as it moves over a different surface."),
            ("cP / mT / cT", "Continental polar (cold, dry); maritime tropical (warm, moist); continental tropical (hot, dry)."),
            ("Front", "The boundary between two air masses of different density."),
            ("Cold front", "Cold air advances under warm air: steep, fast, narrow band of storms."),
            ("Warm front", "Warm air rides up over cold: gentle slope, slow, wide rain area."),
            ("Occluded front", "A cold front that overtakes a warm front and lifts the warm air off the ground."),
            ("Dryline", "Boundary between moist mT and dry cT air on the Plains."),
            ("Outflow boundary", "The leading edge of a thunderstorm's cold outflow."),
            ("Squall line", "A long line of thunderstorms with a gust front."),
            ("Frontogenesis", "The strengthening of a front."),
        ],
        "key_facts": [
            "Code: lowercase c or m = dry or moist; capital A, P, T, E = Arctic, polar, tropical, equatorial.",
            "cP = cold dry winter; mT = warm humid, fuel for severe storms; cT = hot dry desert.",
            "Cold front: steep (1:50 to 1:100), 25-35 mph, narrow storms. Warm front: gentle (1:200), 10-20 mph, wide steady rain.",
            "After a cold front: temperature and dew point fall, pressure rises, wind to W or NW. After a warm front: warmer, more humid, wind to S or SW.",
            "Dryline: sharp dew-point drop, little temperature change. Spring supercell trigger.",
            "Occluded: purple, cold air overtakes the warm front. Stationary: long wet spells.",
        ],
        "quick_check": [
            ("What does the letter 'c' in cP mean?", "Continental: it formed over land, so it is dry."),
            ("Which air mass supplies the moisture for most severe storms east of the Rockies?", "Maritime tropical (mT) air from the Gulf of Mexico."),
            ("Pressure jumps, the wind shifts to the northwest and the temperature drops. What passed?", "A cold front."),
            ("Why is a warm front's rain wide and steady while a cold front's is narrow and heavy?", "A warm front has a gentle slope with gradual lift; a cold front has a steep nose that lifts air violently."),
            ("What is the key difference between a dryline and a cold front?", "A dryline separates dry air from moist air (dew point), not cold from warm."),
        ],
        "cards": [
            {
                "term": "Air mass (cP, mT, cT)",
                "badge": ("AIR MASS", "source region", COLD),
                "analogy": "A giant bowl of soup that tastes like the pot it sat in.",
                "explanation": "A huge body of air with uniform temperature and moisture taken from its source region. Two letters give moisture (c or m) and temperature (A, P, T, E).",
                "why": "Fronts, storms and heat waves are what happens where two different air masses meet.",
            },
            {
                "term": "Cold front",
                "badge": ("COLD", "front", BLUE),
                "analogy": "A snowplow shoving warm air up and out of the way.",
                "explanation": "Cold, dense air advances under warm air. Steep (1:50 to 1:100), fast, a narrow band of heavy showers and storms, then sharply colder and drier air with a northwest wind.",
                "why": "The typical severe-weather and squall-line setup and a top matching question.",
            },
            {
                "term": "Warm front",
                "badge": ("WARM", "front", WARM),
                "analogy": "A slow ramp: warm air creeping up a long gentle slope.",
                "explanation": "Warm air glides over retreating cold air, slope about 1:200. Cirrus, then altostratus, then nimbostratus with long steady rain or snow, and fog near the front.",
                "why": "Explains why the sky thickens slowly before steady rain.",
            },
            {
                "term": "Occluded front",
                "badge": ("OCCLUDED", "purple", PURPLE),
                "analogy": "The fast kid in a race catching the slower kid and squeezing between them and the ground.",
                "explanation": "A cold front overtakes a warm front and the warm air is lifted off the ground. Shown purple with both triangles and half circles on one side. Marks the mature-to-dying stage of a cyclone.",
                "why": "Separates the stages of a cyclone life cycle.",
            },
            {
                "term": "Dryline",
                "badge": ("DRYLINE", "moist | dry", GOLD),
                "analogy": "An invisible fence between a swamp and a desert.",
                "explanation": "The boundary between moist mT air (east) and dry cT air (west) on the southern Plains. Dew point drops sharply across it with little temperature change; it triggers spring storms.",
                "why": "The classic Plains supercell initiation boundary.",
            },
            {
                "term": "Outflow boundary",
                "badge": ("OUTFLOW", "gust front", GREEN),
                "analogy": "The cold breeze that blows out when you open the freezer.",
                "explanation": "The leading edge of cool air spreading out from a thunderstorm. Winds shift and gust, temperature drops, and new storms can form along it.",
                "why": "A major cause of storm regeneration and damaging straight-line winds.",
            },
        ],
    },
    # ------------------------------------------------------------------ 8
    {
        "unit": 3,
        "name": "Meteorology: Mid-Latitude Cyclones",
        "description": "How a low-pressure system forms, grows and dies in the Norwegian model, the weather around a mature low, where U.S. lows are born, and how cyclones differ from hurricanes.",
        "goals": [
            "Put the five stages of the cyclone life cycle in order.",
            "Describe the weather in each part of a mature low.",
            "Name the main U.S. storm tracks and where they form.",
            "Compare mid-latitude cyclones and hurricanes.",
        ],
        "sections": [
            {
                "heading": "The life cycle",
                "body": (
                    "The NORWEGIAN CYCLONE MODEL describes how a mid-latitude (extratropical) cyclone grows from a frontal "
                    "wave.\n\n"
                    "1. STATIONARY FRONT: cold air to the north, warm air to the south, winds blowing along the front in "
                    "opposite directions (shear).\n"
                    "2. CYCLOGENESIS: a small wave forms, often where an upper-level trough or jet streak adds lift. Pressure "
                    "drops at the crest and a low forms.\n"
                    "3. OPEN WAVE: the low deepens; a cold front sweeps around the south and a warm front ahead of it, with "
                    "a warm sector between.\n"
                    "4. OCCLUSION: the faster cold front overtakes the warm front. The storm is usually strongest around this "
                    "time. The meeting point of the three fronts is the TRIPLE POINT.\n"
                    "5. DISSIPATION: the low is cut off from warm air and fills (its pressure rises).\n\n"
                    "Energy comes from the temperature contrast (baroclinic energy): warm air rises and cold air sinks, "
                    "lowering the center of mass. Strong cyclogenesis needs a baroclinic zone and upper-level divergence "
                    "over the low (see the jet-stream chapter). A deepening of 24 hPa in 24 hours at 60 degrees latitude "
                    "(scaled by latitude) is called a BOMB cyclone, or explosive cyclogenesis."
                ),
                "infographic": "cyclone_life_cycle",
            },
            {
                "heading": "Weather around a mature low",
                "body": (
                    "Winds spiral counterclockwise and inward. Walk around the storm:\n\n"
                    "• AHEAD of the warm front (north and east): clouds thicken from cirrus down to nimbostratus, pressure "
                    "falls, steady rain, or snow, or freezing rain if cold air is trapped at the ground.\n"
                    "• WARM SECTOR (south and southeast): warm humid mT air, southerly winds, few clouds or scattered storms. "
                    "In spring this is the tornado zone, especially near the triple point and ahead of the cold front.\n"
                    "• BEHIND the cold front (west and southwest): clearing, colder, gusty northwest winds, rising pressure.\n"
                    "• NORTH and NORTHWEST of the low: the comma-shaped cloud wraps around the center and the heaviest snow "
                    "or blizzard falls on the cold side, where the TROWAL (trough of warm air aloft) feeds a band of snow.\n\n"
                    "WHERE U.S. LOWS FORM. Lee cyclogenesis: air that crosses the Rockies is squeezed over the crest and "
                    "stretched on the lee slope, which spins it up cyclonically. The Gulf Coast and Cape Hatteras (cold land "
                    "meeting the warm Gulf Stream) are the other nurseries.\n\n"
                    "• ALBERTA CLIPPER: forms in the lee of the Canadian Rockies, fast (30-40 mph), dry cP air, light snow "
                    "(1-6 in), strong wind and a sharp temperature drop behind it.\n"
                    "• COLORADO LOW: forms in the lee of the Colorado Rockies, taps Gulf moisture, brings Midwest snowstorms "
                    "and spring severe weather.\n"
                    "• PANHANDLE HOOK: forms near the Texas and Oklahoma panhandles and curves northeast, bringing heavy snow "
                    "and blizzards to the central Plains and upper Midwest.\n"
                    "• GULF LOW: heavy rain, ice in the Southeast, severe storms in the warm sector.\n"
                    "• NOR'EASTER (Hatteras low): deepens along the Gulf Stream and moves up the East Coast."
                ),
            },
            {
                "heading": "Cyclones compared with hurricanes",
                "body": (
                    "Both are lows with counterclockwise spin, converging air and heavy rain. Almost everything else "
                    "differs:\n\n"
                    "• ENERGY: hurricane: latent heat from warm ocean water (26.5 C or warmer). Mid-latitude: temperature "
                    "contrast between air masses.\n"
                    "• CORE: hurricane is WARM-core with no fronts. Mid-latitude is COLD-core with fronts.\n"
                    "• SIZE: hurricane a few hundred km; mid-latitude 1,000 to 3,000 km.\n"
                    "• SHEAR: hurricanes need weak vertical shear; mid-latitude lows need strong shear and a jet above.\n"
                    "• WINDS: strongest near the ground in a hurricane eyewall; aloft in the jet for a mid-latitude low.\n"
                    "• OVER LAND: a hurricane weakens quickly; a mid-latitude cyclone can strengthen.\n"
                    "• SEASON: hurricanes in summer and fall; mid-latitude cyclones strongest late fall to spring.\n"
                    "• EYE: hurricanes have one; mid-latitude lows do not.\n\n"
                    "A hurricane that moves poleward and picks up fronts and a cold core goes through EXTRATROPICAL "
                    "TRANSITION, and may re-intensify as a large damaging storm."
                ),
            },
        ],
        "word_bank": [
            ("Norwegian cyclone model", "The five-stage frontal-wave model of cyclone growth and decay."),
            ("Cyclogenesis", "The formation or strengthening of a cyclone."),
            ("Baroclinic", "Having temperature contrast across a surface of equal pressure; the energy source."),
            ("Warm sector", "The area of warm air between the cold and warm fronts."),
            ("Triple point", "Where the cold, warm and occluded fronts meet."),
            ("TROWAL", "Trough of warm air aloft: a warm tongue wrapping around an occluded low."),
            ("Lee cyclogenesis", "Low formation on the downwind side of mountains."),
            ("Alberta clipper", "A fast, dry, light-snow low from the lee of the Canadian Rockies."),
            ("Colorado low", "A low from the lee of the Colorado Rockies that taps Gulf moisture."),
            ("Nor'easter", "A strong low that deepens off the East Coast along the Gulf Stream."),
            ("Bomb cyclone", "A low that deepens by about 24 hPa or more in 24 hours."),
            ("Extratropical transition", "A tropical cyclone becoming a cold-core, frontal system."),
        ],
        "key_facts": [
            "Five stages: stationary front, cyclogenesis, open wave, occlusion, dissipation. Strongest near occlusion.",
            "Counterclockwise and inward. Tornadoes in the warm sector near the triple point; heaviest snow north and northwest of the low.",
            "Lee cyclogenesis: air stretched on the lee slope spins up. Other nurseries: Gulf Coast and Cape Hatteras.",
            "Alberta clipper: fast, dry, 1-6 in of snow. Colorado low: Gulf moisture, big snows. Nor'easter: coastal flooding and heavy snow.",
            "Hurricane: warm core, latent heat, no fronts, small, weak shear. Mid-latitude: cold core, fronts, big, strong shear.",
            "Bomb cyclone: about 24 hPa in 24 hours.",
        ],
        "quick_check": [
            ("In which stage is a cyclone usually strongest?", "Near occlusion."),
            ("Where is the warm sector?", "South and southeast of the low, between the cold and warm fronts."),
            ("Why do lows form east of the Rockies?", "Air stretches as it descends the lee slope, which spins it cyclonically."),
            ("Which has a warm core, a hurricane or a mid-latitude cyclone?", "A hurricane."),
            ("What does an Alberta clipper bring?", "Fast-moving light snow, strong wind and a sharp drop in temperature."),
        ],
        "cards": [
            {
                "term": "Norwegian cyclone model",
                "badge": ("5 STAGES", "frontal wave", COLD),
                "analogy": "A wave on a rope that grows until it curls over itself.",
                "explanation": "Stationary front, cyclogenesis, open wave, occlusion, dissipation. The low deepens through the open-wave stage and is strongest near occlusion.",
                "why": "The standard framework for reading a surface map.",
            },
            {
                "term": "Warm sector",
                "badge": ("WARM", "sector", WARM),
                "analogy": "The warm slice of pizza between two cold crusts.",
                "explanation": "Warm, humid mT air between the cold and warm fronts, with southerly winds. Spring tornado outbreaks occur here, especially ahead of the cold front.",
                "why": "Tells you where to look for severe storms in a low.",
            },
            {
                "term": "Lee cyclogenesis",
                "badge": ("LEE", "of mountains", PURPLE),
                "analogy": "A skater spinning faster when pulling in her arms.",
                "explanation": "Air squeezed over a mountain crest and stretched on the lee slope gains cyclonic spin, so lows form east of the Rockies.",
                "why": "Explains why the Plains are a cyclone nursery.",
            },
            {
                "term": "Alberta clipper vs. Colorado low",
                "badge": ("TRACKS", "2 storms", ICE),
                "analogy": "A sprinter (clipper) versus a heavyweight (Colorado low).",
                "explanation": "A clipper is fast and dry with 1 to 6 inches of snow. A Colorado low taps Gulf moisture for big snowstorms and spring severe weather.",
                "why": "Frequent matching question on storm types.",
            },
            {
                "term": "Hurricane vs. mid-latitude cyclone",
                "badge": ("WARM vs COLD", "core", RED),
                "analogy": "A furnace (warm core, latent heat) versus a clash of two crowds (cold core, fronts).",
                "explanation": "Hurricanes: warm core, no fronts, need weak shear and warm water, weaken over land. Mid-latitude: cold core, fronts, strong shear, can strengthen over land.",
                "why": "A very common comparison question.",
            },
        ],
    },
    # ------------------------------------------------------------------ 9
    {
        "unit": 3,
        "name": "Meteorology: Jet Streams & Upper-Air Charts",
        "description": "How jet streams form, jet streaks and their quadrants, Rossby waves, upper-air charts and levels, vorticity, thickness, and how the upper atmosphere steers surface storms.",
        "goals": [
            "Compare the polar-front, subtropical and low-level jets.",
            "Identify the rising and sinking quadrants of a jet streak.",
            "Read ridges, troughs and Rossby waves on a 500 hPa chart.",
            "Match each upper-air chart level with what it shows.",
        ],
        "sections": [
            {
                "heading": "Jet streams and Rossby waves",
                "body": (
                    "A JET STREAM is a narrow, fast river of air in the upper troposphere: thousands of km long, hundreds "
                    "wide and a few km deep, with winds over 100 mph in the core. Jets blow west to east in both "
                    "hemispheres, near the tropopause at 9 to 12 km.\n\n"
                    "WHY: the strongest winds sit above the sharpest horizontal temperature contrast. A warm air column is "
                    "taller than a cold one, so pressure surfaces slope down toward the cold side, and the wind (nearly "
                    "geostrophic) strengthens with height up to the tropopause (the THERMAL WIND).\n\n"
                    "• POLAR-FRONT JET: 40-60 degrees latitude, 9-12 km, above the polar front. Wanders widely and steers "
                    "storms.\n"
                    "• SUBTROPICAL JET: 20-30 degrees, about 10-16 km (200 hPa), at the edge of the Hadley cell.\n"
                    "• LOW-LEVEL JET: a night-time southerly wind maximum near 1 km (850 hPa) over the Plains that carries "
                    "Gulf moisture north and feeds nocturnal storms.\n\n"
                    "SEASONS: jets are strongest and farthest south in winter (biggest pole-to-tropics contrast) and weaker "
                    "and farther north in summer. Severe-weather season follows the jet north: Gulf states in early spring, "
                    "the central Plains in May, the northern Plains in June.\n\n"
                    "ROSSBY WAVES: the jet meanders in 3 to 7 long waves around the hemisphere. A RIDGE bulges poleward (warm "
                    "air, high heights); a TROUGH dips equatorward (cold air, low heights). Zonal flow (west to east) means "
                    "mild, fast weather; meridional (wavy) flow means cold outbreaks, heat waves, and stalled storms. A stalled "
                    "ridge, the omega block, causes many heat waves and droughts. The Arctic Oscillation positive phase keeps "
                    "the jet zonal and arctic air locked up north; the negative phase favors cold outbreaks."
                ),
            },
            {
                "heading": "Jet streaks and upper divergence",
                "body": (
                    "Air speeds up between a trough and the downwind ridge, slows from ridge to trough. Where air spreads "
                    "apart aloft (DIVERGENCE) mass is removed, surface pressure falls and air rises. Between a trough and "
                    "the ridge EAST of it the air diverges, so surface lows and storms form east of upper troughs; west of "
                    "the trough is convergence aloft, sinking air and fair weather.\n\n"
                    "A JET STREAK is a local maximum of wind speed in a jet. Looking downstream, the four quadrants behave:\n\n"
                    "• RIGHT ENTRANCE: divergence, rising air, storms favored.\n"
                    "• LEFT EXIT: divergence, rising air, storms favored; a favorite place for cyclogenesis and outbreaks.\n"
                    "• LEFT ENTRANCE and RIGHT EXIT: convergence, sinking air, suppressed weather.\n\n"
                    "Memory aid: 'right in, left out.' A low under the left-exit region of a strong streak can deepen "
                    "rapidly."
                ),
                "infographic": "jet_streak",
            },
            {
                "heading": "Upper-air charts, vorticity and thickness",
                "body": (
                    "Above the surface, maps are drawn on constant PRESSURE surfaces; contours show the height of that "
                    "surface. Low heights mean cold columns (troughs); high heights mean warm columns (ridges). Above the "
                    "friction layer the wind blows nearly parallel to the contours (low heights on the left in the Northern "
                    "Hemisphere); closely spaced contours mean strong wind.\n\n"
                    "• 850 hPa (1.5 km): low-level temperature and moisture, warm and cold advection, the low-level jet, the "
                    "0 C line.\n"
                    "• 700 hPa (3 km): mid-level moisture and vertical motion; the CAP (a 700 hPa temperature of about "
                    "+10 C or warmer over the Plains suppresses surface-based storms).\n"
                    "• 500 hPa (5.5 km): the forecaster's main chart; troughs, ridges, shortwaves, steering flow, vorticity.\n"
                    "• 300 and 250 hPa (9 and 10.5 km): jet stream and jet streaks, upper divergence, isotachs.\n"
                    "• 200 hPa (12 km): subtropical jet; tops of tropical systems.\n\n"
                    "VORTICITY is the spin of air about a vertical axis. Counterclockwise (cyclonic) is positive in the "
                    "Northern Hemisphere. ABSOLUTE vorticity = relative vorticity + Coriolis parameter (eta = zeta + f). "
                    "Where the wind carries higher vorticity toward lower vorticity, POSITIVE VORTICITY ADVECTION (PVA), "
                    "found east of a 500 hPa trough axis, forces rising air and favors surface lows and storms.\n\n"
                    "THICKNESS is the distance between two pressure surfaces (usually 1000 and 500 hPa) and depends only on "
                    "the mean temperature of the layer: greater thickness = warmer air. The 5,400 m (540 dam) line is a "
                    "classic rain-snow dividing line."
                ),
                "infographic": "upper_air_levels",
            },
        ],
        "word_bank": [
            ("Jet stream", "A narrow, fast current of air in the upper troposphere."),
            ("Thermal wind", "The increase of wind with height caused by a horizontal temperature contrast."),
            ("Polar-front jet", "The jet at about 40-60 degrees, above the polar front."),
            ("Subtropical jet", "The jet at about 20-30 degrees, near 200 hPa."),
            ("Low-level jet", "A night-time wind maximum near 1 km that carries Gulf moisture north."),
            ("Rossby wave", "A long wave in the jet; usually 3 to 7 around the hemisphere."),
            ("Ridge / trough", "A poleward bulge (warm) or equatorward dip (cold) in the flow."),
            ("Zonal / meridional", "West-to-east flow; strongly wavy north-south flow."),
            ("Omega block", "A stalled ridge shaped like the Greek letter omega."),
            ("Jet streak", "A local wind-speed maximum within a jet."),
            ("Vorticity / PVA", "Spin of the air; positive vorticity advection forces rising motion."),
            ("Thickness", "Distance between two pressure surfaces; larger means warmer."),
        ],
        "key_facts": [
            "Jets: west to east, near the tropopause (9-12 km), strongest in winter. Polar jet 40-60 degrees; subtropical 20-30 degrees; low-level jet near 850 hPa.",
            "Rising quadrants of a jet streak: right entrance and left exit ('right in, left out').",
            "Surface lows form east of upper troughs (divergence); fair weather west of troughs.",
            "850 hPa 1.5 km; 700 hPa 3 km (cap at +10 C); 500 hPa 5.5 km; 300/250 hPa jets; 200 hPa 12 km.",
            "PVA east of the 500 hPa trough axis = lift. Cyclonic spin is positive in the Northern Hemisphere.",
            "540 dam thickness is the rain-snow line.",
        ],
        "quick_check": [
            ("At what height are jet streams found?", "Near the tropopause, about 9 to 12 km (30,000 to 39,000 ft)."),
            ("Which two jet-streak quadrants have rising air?", "The right entrance and the left exit."),
            ("Where do surface lows tend to form relative to an upper trough?", "East of it, where air diverges aloft."),
            ("Which chart is the forecaster's most-used?", "500 hPa."),
            ("What does thickness depend on?", "The mean temperature of the layer; larger thickness means warmer air."),
        ],
        "cards": [
            {
                "term": "Jet stream",
                "badge": ("JET", "9 to 12 km", GOLD),
                "analogy": "A fast river running through a slower ocean of air.",
                "explanation": "A narrow band of 100+ mph winds near the tropopause blowing west to east. It forms over the sharpest temperature contrast and steers storms.",
                "why": "Severe weather follows the jet's position and strength.",
            },
            {
                "term": "Rossby waves (ridge and trough)",
                "badge": ("WAVES", "ridge | trough", COLD),
                "analogy": "A garden hose waving back and forth.",
                "explanation": "The jet meanders in 3 to 7 long waves. Ridges bulge poleward with warm air; troughs dip equatorward with cold air. Stalled ridges cause heat waves.",
                "why": "Reading ridges and troughs is the heart of upper-air charts.",
            },
            {
                "term": "Jet streak quadrants",
                "badge": ("RIGHT IN", "LEFT OUT", WARM),
                "analogy": "Cars speeding up and slowing down on a highway pull air along with them.",
                "explanation": "Looking downstream, the right entrance and left exit have divergence, rising air and falling surface pressure. The other two quadrants sink.",
                "why": "A very common test question on where storms are favored.",
            },
            {
                "term": "Positive vorticity advection (PVA)",
                "badge": ("PVA", "500 hPa", PURPLE),
                "analogy": "A conveyor belt delivering spinning air to a place where it must spread out and rise.",
                "explanation": "Air carrying higher cyclonic spin into lower spin, found east of a 500 hPa trough. It causes upper divergence, rising air and surface lows.",
                "why": "Forecasters' main sign of large-scale lift.",
            },
            {
                "term": "Upper-air levels",
                "badge": ("500 hPa", "5.5 km", GREEN),
                "analogy": "A stack of floors, each with its own job.",
                "explanation": "850 hPa (1.5 km): low-level moisture and warmth. 700 hPa (3 km): the cap. 500 hPa (5.5 km): troughs and ridges. 300/250 hPa: the jet. 200 hPa (12 km): subtropical jet.",
                "why": "Matching each level to its use is an easy point.",
            },
        ],
    },
    # ------------------------------------------------------------------ 10
    {
        "unit": 3,
        "name": "Meteorology: Oceans, ENSO, Atmospheric Rivers & Terrain",
        "description": "How oceans fuel storms, how El Nino and La Nina shift weather, atmospheric rivers and the Pineapple Express, rain shadows, downslope and upslope flow.",
        "goals": [
            "Explain why ocean heat content matters more than surface temperature for hurricanes.",
            "Describe neutral, El Nino and La Nina conditions and their U.S. effects.",
            "Describe atmospheric rivers and how they are measured.",
            "Work through a rain-shadow calculation.",
        ],
        "sections": [
            {
                "heading": "Oceans and lakes as fuel",
                "body": (
                    "Warm water is fuel. OCEAN HEAT CONTENT, the heat stored in the upper ocean, matters more to a hurricane "
                    "than the surface temperature alone, because a storm churns up water from below. Over a thin warm layer "
                    "the storm stirs up cold water and weakens itself, leaving a COLD WAKE 1 to 5 C cooler than the "
                    "surroundings that can weaken a second storm. Over the Loop Current or a warm eddy, warm water reaches "
                    "100 m or more, so rapid intensification is favored. Forecasters map tropical cyclone heat potential "
                    "from the depth of the 26 C isotherm.\n\n"
                    "The Gulf Stream and Loop Current carry heat poleward. Cold continental air crossing the warm Gulf Stream "
                    "is heated and moistened from below, which is why nor'easters deepen so quickly offshore. The Gulf of "
                    "Mexico is the moisture source for nearly all severe weather east of the Rockies. The Great Lakes do the "
                    "same on a smaller scale in late fall and early winter, before they cool or freeze, which is when "
                    "lake-effect snow peaks. FETCH, the distance wind blows over open water, controls wave height and how "
                    "much heat and moisture the air picks up."
                ),
            },
            {
                "heading": "ENSO and other ocean patterns",
                "body": (
                    "ENSO (El Nino-Southern Oscillation) is a coupled ocean-atmosphere cycle in the tropical Pacific. The "
                    "ocean part is El Nino (warming) or La Nina (cooling) of the central and eastern Pacific; the "
                    "atmospheric part, the Southern Oscillation, is a see-saw in pressure between Tahiti and Darwin. They "
                    "are linked by the WALKER CIRCULATION: rising air over the warm western Pacific, eastward flow aloft, "
                    "sinking over the cool east, and westward trade winds at the surface.\n\n"
                    "• NEUTRAL: strong easterly trade winds pile warm water in the west; cold, nutrient-rich water upwells off "
                    "Peru; the THERMOCLINE (boundary between warm surface water and cold deep water) is shallow in the east "
                    "and deep in the west.\n"
                    "• EL NINO: trades weaken, warm water and rising air shift east, upwelling off South America weakens, the "
                    "thermocline flattens, the Southern Oscillation index goes negative.\n"
                    "• LA NINA: stronger trades and upwelling, colder than average water in the central and east Pacific, a "
                    "steeper thermocline and a stronger Walker circulation.\n\n"
                    "NOAA uses the Nino 3.4 region: an anomaly of +0.5 C or more (El Nino) or -0.5 C or less (La Nina). An "
                    "EPISODE needs the three-month running mean, the Oceanic Nino Index (ONI), to meet the threshold for "
                    "at least five consecutive overlapping seasons. (Since February 2026 NOAA's official index is the Relative ONI, RONI, which subtracts the tropics-wide warming trend; the older ONI is still published and used on most tests.) Events recur every 2 to 7 years; El Nino lasts 9 to 12 "
                    "months, La Nina often 1 to 3 years.\n\n"
                    "EFFECTS (tendencies only): El Nino: stronger subtropical jet, wetter southern U.S., milder north, fewer "
                    "Atlantic hurricanes (more shear), more Pacific hurricanes. La Nina: drier South and Southwest, wetter "
                    "Pacific Northwest and Ohio Valley, colder northern Plains, more Atlantic hurricanes (less shear).\n\n"
                    "OTHER PATTERNS: INDIAN OCEAN DIPOLE (IOD), a sea-surface temperature see-saw across the Indian Ocean; "
                    "MADDEN-JULIAN OSCILLATION (MJO), an eastward pulse of tropical rain that circles the globe in 30 to 60 "
                    "days; PACIFIC DECADAL OSCILLATION (PDO), a North Pacific pattern that lasts decades."
                ),
                "infographic": "enso_phases",
            },
            {
                "heading": "Atmospheric rivers",
                "body": (
                    "An ATMOSPHERIC RIVER (AR) is a long, narrow corridor of strong water-vapor transport in the lower "
                    "troposphere, about 400 to 600 km wide and typically 2,000 km or more long. ARs carry over 90 percent of the vapor "
                    "moving poleward in the middle latitudes (Zhu and Newell, 1998; the exact share depends on how ARs are detected), usually along the warm side of a cyclone's cold front, mostly "
                    "in the lowest 1 to 3 km. An average AR carries about as much water vapor as the Mississippi River at its "
                    "mouth; strong ARs carry roughly 7.5 to 15 times as much.\n\n"
                    "The PINEAPPLE EXPRESS draws tropical moisture from near Hawaii to the U.S. West Coast. When an AR hits "
                    "the coastal ranges, orographic lift makes extreme rain and snow. ARs supply roughly 30 to 50 percent of "
                    "the West Coast's yearly precipitation and refill its snowpack, but a slow or stalled one causes floods "
                    "and debris flows. ARs are measured by INTEGRATED WATER VAPOR TRANSPORT (IVT), in kg per meter per "
                    "second; about 250 is a common AR threshold. The AR scale runs from AR 1 (weak, mostly beneficial) to "
                    "AR 5 (exceptional, mostly hazardous). An AR is not a jet stream; it is a river of moisture steered by "
                    "the jets."
                ),
            },
            {
                "heading": "Terrain",
                "body": (
                    "Mountains lift air (OROGRAPHIC lift): windward slopes get heavy rain and snow, and the leeward side lies "
                    "in a RAIN SHADOW. On the windward side the air cools at the dry rate to its LCL and at the slower moist "
                    "rate inside the cloud, and most of its water falls out. On the lee side the air sinks and warms at the "
                    "full dry rate, so it arrives warmer and drier than it started. That is why deserts and dry grasslands "
                    "lie east of the Sierra Nevada, east of the Cascades and east of the Rockies.\n\n"
                    "Worked example: sea-level air at 20 C with a 12 C dew point crosses a 3,000 m range. LCL = 125 x "
                    "(20 - 12) = 1,000 m at 10 C. In cloud from 1,000 to 3,000 m at 6 C/km, the summit is 10 - 12 = -2 C. "
                    "Descending 3,000 m at 10 C/km gives -2 + 30 = 28 C. The lee side is 8 C warmer (4 C/km times 2 km of "
                    "cloud) and the relative humidity drops from about 60 percent to about 20 percent.\n\n"
                    "Downslope winds: warm dry FOEHN winds (Chinook, Santa Ana) and cold KATABATIC winds off plateaus and ice "
                    "sheets. UPSLOPE flow: easterly winds on the High Plains push air up toward the Rockies and produce "
                    "heavy upslope snow along the Front Range and help lift moist air for spring storms. Mountains anchor "
                    "afternoon thunderstorms through heated-slope (anabatic) winds, focus flash floods in steep canyons, "
                    "and weaken hurricanes that cross them by cutting off warm moist inflow."
                ),
                "infographic": "rain_shadow",
            },
        ],
        "word_bank": [
            ("Ocean heat content", "Heat stored in the upper ocean; matters more to hurricanes than surface temperature."),
            ("Cold wake", "A track of cooler water left behind by a hurricane."),
            ("Fetch", "The distance wind blows over open water."),
            ("ENSO", "The coupled El Nino-Southern Oscillation cycle in the tropical Pacific."),
            ("Walker circulation", "East-west overturning of air across the tropical Pacific."),
            ("Thermocline", "The boundary between warm surface water and cold deep water."),
            ("ONI", "Oceanic Nino Index: three-month running mean of the Nino 3.4 anomaly."),
            ("IOD / MJO / PDO", "Indian Ocean Dipole; Madden-Julian Oscillation; Pacific Decadal Oscillation."),
            ("Atmospheric river", "A long narrow corridor of strong water-vapor transport."),
            ("IVT", "Integrated water vapor transport, in kg per meter per second."),
            ("Orographic lift", "Air forced up by mountains."),
            ("Rain shadow", "The dry lee side of a mountain range."),
            ("Foehn / Chinook", "A warm dry downslope wind."),
            ("Katabatic wind", "A cold, dense wind flowing downslope."),
        ],
        "key_facts": [
            "Ocean heat content (depth of the 26 C water) drives hurricane intensification; cold wakes weaken slow storms.",
            "El Nino: weak trades, warm water east, flat thermocline, fewer Atlantic hurricanes, wetter southern U.S. La Nina: the reverse.",
            "El Nino or La Nina: Nino 3.4 anomaly at +0.5 C or -0.5 C; an episode needs five overlapping three-month seasons (ONI). Every 2 to 7 years.",
            "AR: 400-600 km wide, 1,600+ km long, 90 percent of poleward vapor, IVT about 250 kg/m/s; AR 1 to AR 5.",
            "Rain shadow: cool at 10 C/km to LCL, 6 C/km in cloud, warm at 10 C/km descending. The example gives 28 C on the lee (8 C warmer).",
            "Foehn: warm dry. Katabatic: cold dense. Upslope snow: easterly flow on the High Plains.",
        ],
        "quick_check": [
            ("What does the thermocline do in El Nino?", "It flattens (deepens in the east), so upwelling brings up only warm water."),
            ("Why are Atlantic hurricanes fewer in El Nino years?", "Stronger upper-level westerlies raise vertical wind shear."),
            ("What does IVT measure?", "The total horizontal flux of water vapor through the air column, in kg per meter per second."),
            ("Air at 20 C crosses a ridge with moist and dry lapse rates 6 and 10 C/km, 2 km of cloud. How much warmer is the lee side?", "8 C: (10 - 6) x 2 km."),
            ("Which kind of downslope wind is cold?", "A katabatic wind."),
        ],
        "cards": [
            {
                "term": "El Nino",
                "badge": ("EL NINO", "warm phase", WARM),
                "analogy": "The bathtub water sloshing east.",
                "explanation": "Trades weaken, warm water and rising air shift east, upwelling off Peru decreases, the thermocline flattens. Wetter southern U.S., fewer Atlantic hurricanes.",
                "why": "A core long-range forecasting concept.",
            },
            {
                "term": "La Nina",
                "badge": ("LA NINA", "cold phase", BLUE),
                "analogy": "Normal turned up: stronger trades, colder east.",
                "explanation": "Stronger trades and upwelling, a steeper thermocline, stronger Walker circulation. Drier southern U.S., wetter Pacific Northwest, more Atlantic hurricanes.",
                "why": "The partner to El Nino on tests.",
            },
            {
                "term": "Ocean heat content",
                "badge": ("HEAT", "26 C depth", RED),
                "analogy": "A thick warm bath versus a thin film of warm water over ice.",
                "explanation": "The heat stored in the upper ocean. Hurricanes churn up water from below, so deep warm water (Loop Current) feeds them and shallow warm water makes a cold wake that weakens them.",
                "why": "Explains rapid intensification and weakening.",
            },
            {
                "term": "Atmospheric river",
                "badge": ("AR", "moisture river", ICE),
                "analogy": "A fire hose of vapor aimed at the coast.",
                "explanation": "A long, narrow corridor of moisture transport, about 90 percent of poleward vapor. Hits the West Coast as the Pineapple Express, giving big rain and snow, and sometimes floods.",
                "why": "A modern hot topic: both water supply and flood hazard.",
            },
            {
                "term": "Rain shadow",
                "badge": ("SHADOW", "lee side", GOLD),
                "analogy": "A wet sponge squeezed on one side, leaving the other dry.",
                "explanation": "Air rises and rains out on the windward side, then sinks and warms at the dry rate on the lee side, arriving warmer and drier. Deserts lie in rain shadows.",
                "why": "Test-day calculations use the 10 and 6 C/km rates.",
            },
            {
                "term": "Foehn vs. katabatic wind",
                "badge": ("DOWNSLOPE", "warm vs cold", PURPLE),
                "analogy": "A hairdryer versus a cold slide.",
                "explanation": "Foehn winds (Chinook, Santa Ana) are warm and dry from compression. Katabatic winds are cold, dense air draining off plateaus and ice sheets.",
                "why": "Distinguishing the two is a standard question.",
            },
        ],
    },
    # ------------------------------------------------------------------ 11
    {
        "unit": 3,
        "name": "Meteorology: Severe-Weather Clouds",
        "description": "Cloud families and levels, cumuliform versus stratiform, the growth from cumulus to cumulonimbus, and the accessory clouds: anvil, mammatus, wall, shelf, roll and scud.",
        "goals": [
            "Group clouds by level and name the four Latin roots.",
            "Explain how a thunderstorm grows from cumulus to cumulonimbus.",
            "Tell a wall cloud from a shelf cloud and a funnel from scud.",
            "Match each accessory cloud with what it means.",
        ],
        "sections": [
            {
                "heading": "Cloud families and levels",
                "body": (
                    "The 2027 rules only cover clouds tied to severe weather, but you must be able to place a cumulonimbus "
                    "among the families. Names come from four roots: CUMULUS (heap), STRATUS (layer), CIRRUS (curl of hair), "
                    "NIMBUS (rain-bearing); ALTO means mid-level.\n\n"
                    "• HIGH (5-13 km): cirrus, cirrostratus, cirrocumulus; ice crystals; no precipitation reaches the ground.\n"
                    "• MIDDLE (2-7 km): altostratus, altocumulus; droplets (often supercooled); light rain or snow, virga.\n"
                    "• LOW (surface-2 km): stratus, stratocumulus, nimbostratus; droplets; drizzle to steady rain or snow.\n"
                    "• VERTICAL DEVELOPMENT: cumulus, towering cumulus (congestus), cumulonimbus; droplets below, ice above.\n\n"
                    "CUMULIFORM clouds grow upward in unstable air from rising bubbles (m/s, up to 50 m/s in supercells): "
                    "puffy, showery precipitation, bumpy air. STRATIFORM clouds spread in layers in stable air with gentle lift "
                    "(cm/s): featureless sheets, steady precipitation, smooth air. The difference is stability, not height.\n\n"
                    "A deep cumulonimbus reflects most sunlight (albedo near 0.9), so it is the brightest cloud on visible "
                    "satellite images and has the coldest tops on infrared. Thin cirrus looks gray on visible imagery but "
                    "can look as cold as a storm on infrared. Cloud droplets (0.01-0.02 mm) fall only about 1 cm/s, so "
                    "rain has to grow about a million times in volume before it falls out."
                ),
                "infographic": "cloud_families",
            },
            {
                "heading": "From cumulus to cumulonimbus",
                "body": (
                    "1. CUMULUS (humilis, then mediocris): fair-weather puffs with flat bases at the LCL. If a stable layer "
                    "caps them, they stop here.\n"
                    "2. TOWERING CUMULUS (cumulus congestus, TCU): taller than wide with a cauliflower top, up to about 6 km. "
                    "Showers can fall but no lightning yet.\n"
                    "3. CUMULONIMBUS CALVUS ('bald'): the top begins to freeze and soften; the first lightning appears.\n"
                    "4. CUMULONIMBUS CAPILLATUS ('hairy'): the top is fibrous ice. With a spreading anvil it is capillatus "
                    "INCUS.\n\n"
                    "Mature tops reach 12-15 km in mid-latitudes, up to about 18 km in the tropics. The ANVIL forms because "
                    "a rising parcel stays buoyant only while warmer than its surroundings; at the tropopause the "
                    "temperature stops falling, the parcel is suddenly colder than the air around it, and it spreads out. "
                    "Winds at jet level carry the ice downwind, so the anvil can stretch hundreds of km. An OVERSHOOTING TOP "
                    "is a dome rising above the anvil where the updraft's momentum carries it into the stratosphere; a "
                    "persistent one marks a very strong updraft. A PYROCUMULONIMBUS is a cumulonimbus driven by intense heat "
                    "from a large wildfire or volcano, not a front. Only a cumulonimbus makes thunder, lightning and hail; "
                    "cirrus, even anvil blow-off, does not."
                ),
            },
            {
                "heading": "Accessory clouds and features",
                "body": (
                    "• ANVIL (incus): ice shelf spread downwind at the tropopause.\n"
                    "• OVERSHOOTING TOP: strong updraft punching into the stratosphere.\n"
                    "• MAMMATUS: pouches under the anvil from sinking cold, cloudy air; common with strong storms, often seen "
                    "as the storm leaves; not a tornado sign.\n"
                    "• PILEUS: a thin smooth cap over a rapidly rising tower.\n"
                    "• WALL CLOUD (murus): a persistent, often rotating lowering below the rain-free base; usually on the "
                    "south or southwest inflow side; most tornadoes form from rotating wall clouds.\n"
                    "• TAIL CLOUD (cauda) and BEAVER TAIL (flumen): bands of cloud and inflow feeding a supercell updraft.\n"
                    "• CLEAR SLOT: clearing wrapped around the wall cloud from the rear-flank downdraft; can precede a tornado.\n"
                    "• RAIN-FREE BASE: the main updraft base of a supercell.\n"
                    "• FLANKING LINE: row of growing cumulus feeding the main tower.\n"
                    "• SHELF CLOUD (arcus): wedge on the leading edge of a gust front, smooth top and ragged underside; "
                    "straight-line winds follow.\n"
                    "• ROLL CLOUD (arcus volutus): a detached horizontal tube along an outflow boundary; not a tornado.\n"
                    "• SCUD (fractus): ragged, low fragments below a storm, not rotating; the classic false tornado report.\n"
                    "• FUNNEL CLOUD (tuba): rotating condensation funnel not touching the ground; a tornado once the "
                    "circulation reaches the ground.\n"
                    "• VIRGA: precipitation evaporating before reaching the ground; evaporative cooling can feed a microburst.\n\n"
                    "WALL CLOUD or SHELF CLOUD? A wall cloud hangs below the updraft in the rain-free part of the storm, air "
                    "rises into it, and it may rotate: tornado risk. A shelf cloud sits on the leading edge of the storm "
                    "and marks cold air rushing out: a wind gust is coming."
                ),
                "infographic": "storm_cloud_anatomy",
            },
        ],
        "word_bank": [
            ("Cumulus", "A heap cloud; grows upward in unstable air."),
            ("Stratus", "A layer cloud; spreads in stable air."),
            ("Cirrus", "A high, wispy ice-crystal cloud."),
            ("Nimbus", "Rain-bearing; part of nimbostratus and cumulonimbus."),
            ("Towering cumulus", "Cumulus congestus: tall cauliflower tower that can shower."),
            ("Cumulonimbus", "The thunderstorm cloud: lightning, hail, heavy rain."),
            ("Anvil", "The ice shelf spreading downwind at the tropopause."),
            ("Overshooting top", "A dome above the anvil from a very strong updraft."),
            ("Mammatus", "Pouches under the anvil from sinking air."),
            ("Wall cloud", "A lowering under the rain-free base; tornado risk."),
            ("Shelf cloud", "A wedge on the storm's leading edge; wind gust."),
            ("Roll cloud", "A detached tube along an outflow boundary."),
            ("Scud", "Ragged non-rotating fragments; often mistaken for a funnel."),
            ("Virga", "Precipitation that evaporates before reaching the ground."),
        ],
        "key_facts": [
            "Cumulus, stratus, cirrus, nimbus. High 5-13 km (ice); middle 2-7 km; low 0-2 km; cumulus and cumulonimbus span levels.",
            "Cumuliform = unstable, showery, m/s lift. Stratiform = stable, steady, cm/s lift.",
            "Cu to congestus (about 6 km) to Cb calvus to Cb capillatus incus (12-15 km). Only Cb makes thunder, lightning and hail.",
            "Anvil: updraft hits the stable tropopause. Overshooting top: strong updraft. Pyrocumulonimbus: heat source, not a front.",
            "Wall cloud: tornado risk, rain-free base, inflow side. Shelf cloud: gust front, strong wind. Roll cloud: detached tube. Scud: not rotating.",
            "Mammatus: sinking air; not a tornado sign. Cb albedo about 0.9: brightest on visible, coldest on IR.",
        ],
        "quick_check": [
            ("What does it mean if an anvil spreads out?", "The updraft has hit the stable stratosphere and cannot rise further."),
            ("Which cloud is a tornado precursor, a wall cloud or a shelf cloud?", "A wall cloud."),
            ("Which is attached to the storm: a shelf cloud or a roll cloud?", "A shelf cloud; a roll cloud is detached."),
            ("What is scud?", "Ragged, non-rotating low cloud fragments, often mistaken for a funnel."),
            ("Why is cirrus not a storm cloud?", "It makes no lightning or hail; only cumulonimbus does."),
        ],
        "cards": [
            {
                "term": "Cumulonimbus",
                "badge": ("Cb", "thunderstorm", PURPLE),
                "analogy": "A cumulus cloud that grew up to the ceiling and spread out.",
                "explanation": "A tall cloud with a flat spreading anvil and tops of 12 to 15 km. Only this cloud makes thunder, lightning and hail.",
                "why": "The central cloud of the whole event.",
            },
            {
                "term": "Anvil and overshooting top",
                "badge": ("ANVIL", "tropopause", ICE),
                "analogy": "A balloon bumping the ceiling and spreading flat.",
                "explanation": "Rising air hits the stable tropopause and spreads downwind. A dome above it, the overshooting top, marks an updraft strong enough to punch into the stratosphere.",
                "why": "A sign of a strong, probably severe storm.",
            },
            {
                "term": "Wall cloud",
                "badge": ("WALL", "tornado risk", RED),
                "analogy": "A funnel's cradle under the rain-free base.",
                "explanation": "An abrupt, persistent, often rotating lowering below the rain-free base, usually on the inflow side. Tornadoes most often form from rotating wall clouds.",
                "why": "The most important visual warning sign.",
            },
            {
                "term": "Shelf cloud (arcus)",
                "badge": ("SHELF", "gust front", WARM),
                "analogy": "The lip of a cold wave breaking at the edge of the storm.",
                "explanation": "A low wedge on the leading edge of a storm with a smooth top and ragged underside. Warm air is lifted over the gust front; strong straight-line winds follow.",
                "why": "Not a tornado: it warns of a wind gust.",
            },
            {
                "term": "Mammatus",
                "badge": ("MAMMATUS", "pouches", GOLD),
                "analogy": "Cold lumpy cloud pockets hanging down like udders.",
                "explanation": "Pouches under an anvil where cold, cloudy air sinks into drier air. Common with strong storms; not itself a tornado sign.",
                "why": "A well-known pitfall in matching questions.",
            },
            {
                "term": "Scud and funnel clouds",
                "badge": ("SCUD", "vs funnel", GREEN),
                "analogy": "Torn rags versus a spinning top.",
                "explanation": "Scud is ragged, non-rotating low cloud. A funnel cloud is a rotating condensation funnel that has not reached the ground; it becomes a tornado when the circulation does.",
                "why": "Classic false tornado reports come from scud.",
            },
        ],
    },
]
