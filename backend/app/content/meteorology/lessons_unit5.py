"""Unit 5 -- Tropical, Winter & Long-Lived Weather: tropical cyclone
formation and life cycle, hurricane structure and intensity, storm surge,
winter storms, and droughts, heat waves and fire weather. Same lesson-chapter
format as lessons_unit1.py. Written in our own words from NOAA / NWS-style facts.
"""

from app.content.meteorology.svg import BLUE, COLD, GOLD, GREEN, ICE, PURPLE, RED, WARM

UNIT5 = [
    # ------------------------------------------------------------------ 17
    {
        "unit": 5,
        "name": "Meteorology: Tropical Cyclones -- Formation & Life Cycle",
        "description": "The hurricane heat engine, the seven formation ingredients, basins and names, the life-cycle stages, why storms weaken, rapid intensification, and what steers a track.",
        "goals": [
            "Explain how latent heat powers a warm-core tropical cyclone.",
            "List the conditions for formation and say where and when storms form.",
            "Order the stages from disturbance to major hurricane.",
            "Explain what steers a hurricane and why storms weaken.",
        ],
        "sections": [
            {
                "heading": "The heat engine and where storms form",
                "body": (
                    "A TROPICAL CYCLONE is a warm-core, fronts-free low over tropical or subtropical water that runs on LATENT "
                    "HEAT. Warm sea water evaporates into inflowing air; when that vapor condenses in the eyewall and "
                    "rainbands, the latent heat warms the core, lowers surface pressure, and draws in more air. The name depends "
                    "on the basin: HURRICANE (North Atlantic, eastern and central North Pacific), TYPHOON (western North "
                    "Pacific), CYCLONE (Indian Ocean, South Pacific). Spin is counterclockwise in the Northern Hemisphere and "
                    "clockwise in the Southern.\n\n"
                    "A hurricane is a HEAT ENGINE: heat in at the warm sea (about 300 K), a share converted to wind, the rest "
                    "lost from the cold outflow near the tropopause (about 200 K). The Carnot limit is (Tin - Tout) / Tin; "
                    "for 301 K and 200 K that is about 0.34. Real storms get far less. An average hurricane rains about 1.5 cm "
                    "a day over a circle of radius 665 km, releasing about 5 x 10^19 J of latent heat per day.\n\n"
                    "FORMATION NEEDS (all together): water of 26.5 C (80 F) or warmer through about 50 m; an unstable atmosphere; "
                    "a moist middle troposphere (dry air, such as the Saharan Air Layer, kills storms); LOW vertical wind shear "
                    "(under about 10 m/s, 850 to 200 hPa); the Coriolis effect (at least about 5 degrees from the equator); a "
                    "pre-existing disturbance; and upper-level divergence. Most form between 5 and 20 degrees latitude. No "
                    "storm has crossed the equator, and the South Atlantic and southeast Pacific almost never have one (cold "
                    "water, strong shear).\n\n"
                    "SEEDS: about 60 percent of Atlantic tropical storms and 85 percent of major hurricanes grow from AFRICAN "
                    "EASTERLY WAVES leaving Africa every 3-4 days; those near the Cabo Verde Islands are Cape Verde storms. "
                    "Early and late storms often come from old fronts or the Central American gyre in the Gulf, Caribbean or "
                    "off the Southeast coast. The TUTT (tropical upper-tropospheric trough) shears storms beneath it but can "
                    "act as an outflow channel for storms southeast of its low. El Nino raises Atlantic shear and suppresses "
                    "hurricanes; La Nina does the reverse."
                ),
                "infographic": "tc_conditions",
            },
            {
                "heading": "Basins, names and stages",
                "body": (
                    "BASINS: the North Atlantic season runs June 1 to November 30 and peaks about September 10; the eastern "
                    "North Pacific May 15 to November 30 (peak late August); the central Pacific June 1 to November 30. The "
                    "western North Pacific is year-round and the busiest (about a third of the world's 80-90 storms a year). "
                    "The North Indian basin has two peaks (May and October-November) around the monsoon. The Southwest "
                    "Indian season runs November 15 to April 30, the Australian region and South Pacific November 1 to April "
                    "30. The Atlantic averages (1991-2020) about 14 named storms, 7 hurricanes and 3 major hurricanes. Per "
                    "unit area the eastern Pacific is busiest, but most of its storms head out to sea over cold water.\n\n"
                    "NAMES: a storm is named at tropical-storm strength (34 kt, 39 mph). Atlantic: six rotating lists of 21 names "
                    "(no Q, U, X, Y, Z), alternating male and female, kept by the WMO. Names of very deadly or costly storms "
                    "(Andrew, Katrina, Sandy, Harvey, Maria, Ian, Ida, Helene) are retired. The Greek alphabet was used in "
                    "2005 and 2020, then discontinued in 2021 for a supplemental name list. Eastern Pacific: six lists of 24; "
                    "central Pacific: Hawaiian names; western Pacific: a list of 140 names from 14 countries.\n\n"
                    "STAGES (1-minute sustained wind):\n"
                    "• TROPICAL DISTURBANCE: organized thunderstorms 200-600 km across lasting 24 hours or more; no closed circulation. "
                    "A tropical wave is a common seed; an INVEST (90-99 with a basin letter) is one the NHC is investigating. "
                    "A POTENTIAL TROPICAL CYCLONE is a disturbance expected to bring tropical-storm or hurricane conditions "
                    "to land within 48 hours, so advisories start early.\n"
                    "• TROPICAL DEPRESSION: closed circulation, 38 mph (33 kt) or less; numbered.\n"
                    "• TROPICAL STORM: 39-73 mph (34-63 kt); named.\n"
                    "• HURRICANE: 74 mph (64 kt) or more. MAJOR HURRICANE: Category 3 or higher, 111 mph (96 kt) or more.\n"
                    "Afterwards a storm dissipates or becomes POST-TROPICAL (extratropical or a remnant low). A SUBTROPICAL "
                    "cyclone is a hybrid with a broad lopsided wind field and partly cold core.\n\n"
                    "UNITS: 1 kt = 1.151 mph = 1.852 km/h = 0.514 m/s. U.S. agencies use the 1-minute wind at 10 m; most others use "
                    "10 minutes, about 0.88-0.93 times as large. Gusts run 20-30 percent above sustained wind. Worked example: "
                    "117 km/h / 1.852 = 63.2 kt = 72.7 mph: just under hurricane strength (119 km/h)."
                ),
            },
            {
                "heading": "Weakening, rapid intensification and tracks",
                "body": (
                    "WHY STORMS WEAKEN: loss of fuel over land and increased friction (wind slows, air fills the low); cold "
                    "water, including the storm's own cold wake; vertical wind shear, which tilts the warm core; dry air; "
                    "mountains (Hispaniola, Cuba, Taiwan, the Sierra Madre); and eyewall replacement. Weakening does not mean "
                    "safe: remnants of Ida (2021) and Helene (2024) caused deadly inland flooding.\n\n"
                    "RAPID INTENSIFICATION (RI): an increase of at least 30 kt (35 mph) in maximum sustained wind in 24 "
                    "hours. It is favored by very warm, deep water (high ocean heat content, such as the Loop Current), low "
                    "shear, moist air, strong outflow and a small organized core. Hard to forecast, and most dangerous near "
                    "the coast.\n\n"
                    "EXTRATROPICAL TRANSITION: moving poleward into the westerlies, a storm gains fronts, loses its warm core, "
                    "and its wind field spreads; it may weaken or re-intensify (Sandy, 2012). The FUJIWHARA EFFECT: two cyclones "
                    "within about 1,400 km rotate around a point between them (counterclockwise in the Northern Hemisphere); "
                    "the weaker may be absorbed.\n\n"
                    "STEERING: storms follow the average wind through a deep layer (about 850-200 hPa). South of about 25N, "
                    "trade winds carry them west or west-northwest at 10-20 mph. At the western end of the Bermuda-Azores high "
                    "they turn north, then RECURVE northeast into the westerlies, often accelerating to 30-50 mph. A strong "
                    "high pushes storms into the Gulf or Caribbean; a trough over the eastern U.S. pulls them north and out to "
                    "sea. Weak steering lets a storm stall or loop (Harvey 2017, Florence 2018, Dorian 2019). A block can force a "
                    "left hook into the coast (Sandy). BETA DRIFT slowly moves storms poleward and westward.\n\n"
                    "KRAFT RULE: maximum storm-total rain (in) is about 100 divided by forward speed (kt): 5 in at 20 kt, 25 in "
                    "at 4 kt. A slow storm rains longer on one place."
                ),
            },
        ],
        "word_bank": [
            ("Tropical cyclone", "A warm-core, fronts-free low over warm tropical water."),
            ("Latent heat", "Energy released when vapor condenses; the engine of a hurricane."),
            ("Hurricane / typhoon / cyclone", "The same storm named by basin."),
            ("African easterly wave", "A trough in the trade winds that seeds many Atlantic storms."),
            ("Cape Verde storm", "A storm that forms near the Cabo Verde Islands."),
            ("Tropical disturbance", "An organized area of thunderstorms without a closed circulation."),
            ("Invest", "A disturbance flagged by the NHC for study, numbered 90-99."),
            ("Potential tropical cyclone", "A system expected to bring tropical-storm winds to land within 48 hours."),
            ("Major hurricane", "Category 3 or higher, 111 mph or more."),
            ("Rapid intensification", "A gain of 30 kt or more in 24 hours."),
            ("Fujiwhara effect", "Two cyclones rotating around a common point."),
            ("Recurvature", "A storm turning northeast into the westerlies."),
            ("Extratropical transition", "A tropical cyclone becoming a frontal, cold-core storm."),
        ],
        "key_facts": [
            "Needs: 26.5 C water to about 50 m, instability, moist mid-levels, low shear (under 10 m/s), at least 5 degrees latitude, a seed, upper divergence.",
            "Hurricane 64 kt = 74 mph = 119 km/h. Tropical storm 34-63 kt; depression 33 kt or less. Major: Cat 3+ (96 kt, 111 mph).",
            "Atlantic season Jun 1 - Nov 30, peak about Sep 10; E. Pacific May 15 - Nov 30; W. Pacific year-round, busiest.",
            "Life cycle: disturbance, depression, tropical storm, hurricane. Named at 34 kt. Retired names: Katrina, Sandy, Ian, Helene.",
            "Weakening: land (fuel and friction), cold water or wake, shear, dry air, mountains, eyewall replacement. RI = 30 kt in 24 h.",
            "Steering: trades west, turn north at the end of the Bermuda high, recurve northeast. Kraft: rain (in) = 100 / speed (kt).",
        ],
        "quick_check": [
            ("What is the energy source of a hurricane?", "Latent heat released as vapor evaporated from warm ocean water condenses."),
            ("Why do tropical cyclones not form at the equator?", "The Coriolis effect is too weak to start rotation (need at least about 5 degrees latitude)."),
            ("What is the first stage of tropical cyclone development?", "A tropical disturbance."),
            ("Which has more effect on Atlantic hurricanes in El Nino years?", "Stronger shear over the Caribbean and Atlantic suppresses them."),
            ("A storm moves at 5 kt. What is the Kraft maximum rain?", "About 20 inches (100 / 5)."),
        ],
        "cards": [
            {
                "term": "Tropical cyclone heat engine",
                "badge": ("ENGINE", "latent heat", WARM),
                "analogy": "A steam engine that burns warm ocean water.",
                "explanation": "Evaporation loads inflowing air with vapor; condensation in the eyewall releases latent heat, warming the core and lowering pressure so more air flows in.",
                "why": "The reason hurricanes need warm water and die over land.",
            },
            {
                "term": "Formation requirements",
                "badge": ("7 NEEDS", "26.5 C + low shear", COLD),
                "analogy": "A recipe where every ingredient is mandatory.",
                "explanation": "Warm water, instability, moist mid-levels, low shear, at least 5 degrees latitude, a seed disturbance and upper-level divergence.",
                "why": "Tests ask for the list or which one is missing.",
            },
            {
                "term": "Stages of development",
                "badge": ("STAGES", "TD, TS, H", GOLD),
                "analogy": "A person growing from child to adult by clear age cutoffs.",
                "explanation": "Disturbance, tropical depression (33 kt or less), tropical storm (34-63 kt, named), hurricane (64 kt or more), major (96 kt or more).",
                "why": "Wind thresholds are asked in knots and mph.",
            },
            {
                "term": "Rapid intensification",
                "badge": ("RI", "30 kt / 24 h", RED),
                "analogy": "A pot of water suddenly boiling over.",
                "explanation": "A gain of at least 30 kt in 24 hours over deep warm water with low shear and a compact core. Hard to forecast; dangerous near the coast.",
                "why": "A modern forecasting challenge.",
            },
            {
                "term": "Steering and recurvature",
                "badge": ("STEER", "high and trough", BLUE),
                "analogy": "A leaf carried by a stream: it follows the large-scale flow.",
                "explanation": "Trades carry storms west; at the Bermuda high's western edge they turn north and recurve northeast into the westerlies. Weak steering means stalls and floods.",
                "why": "The key to reading track maps.",
            },
            {
                "term": "Fujiwhara effect",
                "badge": ("FUJIWHARA", "twin storms", PURPLE),
                "analogy": "Two skaters circling each other.",
                "explanation": "Cyclones within about 1,400 km rotate around a point between them, counterclockwise in the Northern Hemisphere; the weaker may merge.",
                "why": "A named effect that shows up on tests.",
            },
        ],
    },
    # ------------------------------------------------------------------ 18
    {
        "unit": 5,
        "name": "Meteorology: Hurricane Structure, Intensity & Forecasting",
        "description": "Eye, eyewall, rainbands and outflow, the right-side rule, how intensity is measured and forecast (Dvorak, hurricane hunters, NHC products), the Saffir-Simpson scale and ACE.",
        "goals": [
            "Label the parts of a mature hurricane and say what each does.",
            "Explain why the right side of the storm is worst.",
            "Estimate intensity from satellite, radar and aircraft.",
            "Classify a storm on the Saffir-Simpson scale and read NHC products.",
        ],
        "sections": [
            {
                "heading": "Structure",
                "body": (
                    "• EYE: usually 30-65 km (20-40 mi) across; air sinks and warms by compression, so it is the warmest, "
                    "driest part, with light winds and often clear sky; lowest pressure. Pinhole eyes can be under 10 km. The "
                    "calm is temporary: the opposite eyewall arrives with reversed winds. Leaving shelter in the eye is deadly.\n"
                    "• EYEWALL: a ring of towering cumulonimbus around the eye with the strongest winds (the radius of maximum "
                    "winds, typically 10-50 km) and heaviest rain; cloud tops slope outward like a stadium.\n"
                    "• RAINBANDS (spiral or feeder bands): showers and thunderstorms spiraling in; gusts with lulls between. "
                    "Tornadoes form in outer bands, mostly the right-front quadrant.\n"
                    "• INFLOW: lowest 1-2 km, counterclockwise, gaining heat and moisture. OUTFLOW: at 12-16 km, clockwise "
                    "(anticyclonic), forming a cirrus shield; strong outflow helps intensification.\n"
                    "• CENTRAL DENSE OVERCAST (CDO): a solid cloud shield over the core on satellite.\n\n"
                    "WHY THE EYE IS CALM: air spiraling in speeds up (angular momentum) until it cannot reach the center; some "
                    "air from the eyewall top sinks into the eye. A bigger eye is not a stronger storm; intense storms often have "
                    "small, contracting eyes. EYEWALL REPLACEMENT CYCLE: an outer ring forms, chokes off the inner eyewall; wind "
                    "drops and pressure rises, then the storm may re-intensify with a larger eye and broader wind field.\n\n"
                    "RIGHT SIDE: in the Northern Hemisphere forward motion adds to rotation on the right side of the track and "
                    "subtracts on the left. A storm spinning at 100 mph and moving north at 20 mph has about 120 mph on the east "
                    "(right) side and 80 mph on the west. The right-front quadrant has the strongest wind, highest surge and "
                    "most tornadoes. (Official advisory winds already include motion. In the Southern Hemisphere the left side "
                    "is stronger.)\n\n"
                    "TORNADOES and HAIL: almost every landfalling U.S. hurricane spawns at least one tornado, mostly weak (EF0-EF2), "
                    "rain-wrapped, in outer bands 50-300 miles from the center. Hail is rare: updrafts are weak and the freezing "
                    "level is high.\n\n"
                    "SIZE and PRESSURE: size and intensity are independent (tiny Andrew, 1992, Category 5; Sandy's tropical-storm "
                    "winds spanned about 1,000 miles with Category 1 winds). Typical pressure: tropical storm 990-1005 hPa; "
                    "Category 3 about 945-964; Category 5 usually below 920. Records: Tip 1979 (870 hPa), Patricia 2015 (872, "
                    "Western Hemisphere), Wilma 2005 (882, Atlantic)."
                ),
                "infographic": "hurricane_structure",
            },
            {
                "heading": "Measuring and forecasting intensity",
                "body": (
                    "OVER OPEN OCEAN intensity comes from satellites. The DVORAK TECHNIQUE matches cloud patterns (curved band, "
                    "CDO, eye) and the eye-to-cloud-top temperature contrast to a T-number from 1 to 8: T1.0 about 25 kt, "
                    "T2.5 about 35 kt (tropical storm), T4.0 about 65 kt (hurricane), T6.0 about 115 kt, T8.0 about 170 kt.\n\n"
                    "Near land, HURRICANE HUNTER aircraft (USAF WC-130J, NOAA P-3 and G-IV) fly in and drop DROPSONDES; buoys, "
                    "scatterometers and coastal radar fill in. Radar shows an eyewall ring around a weak-echo eye with spiral "
                    "bands, and velocity shows strong inbound and outbound maxima on either side. On infrared, a colder ring "
                    "around a warmer eye means a stronger storm. Water vapor shows dry air; microwave sees through cirrus to "
                    "eyewall replacement.\n\n"
                    "NHC PRODUCTS: the TROPICAL WEATHER OUTLOOK gives 2- and 7-day formation chances (low under 40 percent, medium "
                    "40-60, high over 60); the PUBLIC ADVISORY (5 and 11 a.m./p.m. EDT, intermediate advisories every 3 hours "
                    "when watches or warnings are up); the FORECAST CONE (probable center track to 5 days, about two-thirds "
                    "of past errors; impacts extend far outside it, and the center leaves it about one-third of the time); "
                    "WIND SPEED PROBABILITIES; STORM SURGE WATCHES AND WARNINGS and inundation maps; key messages. A "
                    "SPAGHETTI PLOT shows many model tracks; tight bundles mean confidence. The NHC forecast is close to a "
                    "consensus and beats any single model.\n\n"
                    "ACCUMULATED CYCLONE ENERGY: ACE = 10^-4 times the sum of v^2 (kt) over every 6-hour period while at "
                    "least 34 kt. A hurricane holding 100 kt for 24 hours: 4 x 100^2 x 10^-4 = 4 units. An average Atlantic "
                    "season is roughly 120 units."
                ),
            },
            {
                "heading": "The Saffir-Simpson scale",
                "body": (
                    "The SAFFIR-SIMPSON HURRICANE WIND SCALE rates a hurricane by 1-minute sustained wind only:\n"
                    "• Category 1: 74-95 mph (64-82 kt): some roof, gutter and tree damage, outages.\n"
                    "• Category 2: 96-110 mph (83-95 kt): extensive damage.\n"
                    "• Category 3 (major): 111-129 mph (96-112 kt): devastating; weeks without power.\n"
                    "• Category 4 (major): 130-156 mph (113-136 kt): catastrophic.\n"
                    "• Category 5 (major): 157 mph or more (137 kt or more).\n"
                    "Tropical storm: 39-73 mph (34-63 kt). In km/h: Category 1 is 119-153.\n\n"
                    "PITFALL: since 2010 the scale uses wind only (older tests also list pressure and surge ranges: Category 1 "
                    "980 hPa or more with 4-5 ft surge up to Category 5 below 920 hPa with surge over 18 ft). It does not include "
                    "surge, rain or size, so a Category 1 can be deadlier than a Category 4 if it stalls and floods. There are 5 "
                    "categories and no official Category 6. Saffir-Simpson infers damage from measured wind, the reverse of "
                    "the EF scale, which infers wind from damage.\n\n"
                    "Worked example: 105 mph is Category 2 (96-110); 132 mph is Category 4; 105 / 1.151 = 91 kt, inside 83-95."
                ),
                "infographic": "saffir_simpson",
            },
        ],
        "word_bank": [
            ("Eye", "The calm, warm, sinking center, 30-65 km wide."),
            ("Eyewall", "The ring of strongest wind and heaviest rain around the eye."),
            ("Rainband", "A spiral band of showers and storms feeding the eyewall."),
            ("CDO", "Central dense overcast: the solid cloud shield over the core."),
            ("Outflow", "Air spreading clockwise at the top of the storm."),
            ("Eyewall replacement", "An outer eyewall replaces the inner one, weakening the storm temporarily."),
            ("Right-front quadrant", "The most dangerous part: strongest wind, surge and tornadoes."),
            ("Dvorak technique", "Estimating intensity from satellite cloud patterns."),
            ("Dropsonde", "An instrument package dropped from aircraft into a storm."),
            ("Forecast cone", "The probable track of the center; not the extent of impacts."),
            ("Spaghetti plot", "A map of many model track forecasts."),
            ("ACE", "Accumulated Cyclone Energy: 10^-4 times the sum of v^2 over 6-hour periods."),
            ("Saffir-Simpson scale", "A 1-5 hurricane rating by sustained wind."),
        ],
        "key_facts": [
            "Eye 30-65 km: sinking, warm, calm. Eyewall: strongest wind. Inflow lowest 1-2 km; outflow 12-16 km clockwise.",
            "Right side (N. Hemisphere) is worst: strong wind, surge, tornadoes. Do not add motion to advisory winds.",
            "Dvorak T2.5 = tropical storm, T4.0 = hurricane (65 kt). Hurricane hunters drop dropsondes.",
            "Cone = two-thirds of past track errors; center leaves it a third of the time. Wind probabilities and surge maps show impacts.",
            "ACE = 10^-4 sum v^2 (kt), 6-hour steps, 34 kt or more. Atlantic average about 120.",
            "Saffir-Simpson: Cat 1 74-95, 2 96-110, 3 111-129, 4 130-156, 5 157+ mph. Wind only; no Cat 6.",
        ],
        "quick_check": [
            ("Why is the eye warm and clear?", "Air sinks into it and warms by compression, evaporating the cloud."),
            ("A 100 mph storm moves north at 20 mph. Roughly what wind is on its east side?", "About 120 mph (rotation plus motion)."),
            ("What does the NHC cone show?", "The probable path of the center, not the size of the storm or its impacts."),
            ("A storm has 132 mph sustained winds. What category?", "Category 4."),
            ("Does the Saffir-Simpson scale include storm surge?", "No; it uses sustained wind only."),
        ],
        "cards": [
            {
                "term": "Eye and eyewall",
                "badge": ("EYE", "calm center", GOLD),
                "analogy": "The still center of a spinning ice-cream cone.",
                "explanation": "The eye is a warm, sinking, nearly calm area of 30-65 km. The eyewall ring around it has the strongest wind and heaviest rain.",
                "why": "Never go outside in the eye: the back eyewall follows.",
            },
            {
                "term": "Right-front quadrant",
                "badge": ("RIGHT", "worst side", RED),
                "analogy": "A spinning wheel moving forward: the right side adds speed.",
                "explanation": "In the Northern Hemisphere forward motion adds to rotation on the right side, so wind, surge and tornadoes peak there.",
                "why": "A frequent question on where to be least safe.",
            },
            {
                "term": "Eyewall replacement cycle",
                "badge": ("ERC", "two rings", PURPLE),
                "analogy": "A new ring of fans replacing the old ring.",
                "explanation": "An outer eyewall forms and cuts off the inner one; peak wind drops, pressure rises, then the storm may re-strengthen with a larger eye.",
                "why": "Explains sudden intensity changes in strong storms.",
            },
            {
                "term": "Dvorak technique",
                "badge": ("DVORAK", "T-numbers", ICE),
                "analogy": "Judging a storm's strength by how it looks from space.",
                "explanation": "Cloud pattern and eye-to-top temperature give a T-number from 1 to 8; T2.5 is a tropical storm, T4.0 a hurricane.",
                "why": "How intensity is estimated over open ocean.",
            },
            {
                "term": "Forecast cone",
                "badge": ("CONE", "center only", BLUE),
                "analogy": "A cone of probable positions for the center, not a danger zone.",
                "explanation": "Built from about two-thirds of past track errors; the center may leave it a third of the time and impacts extend well outside.",
                "why": "A top misconception in hurricane communication.",
            },
            {
                "term": "Saffir-Simpson scale",
                "badge": ("1-5", "wind only", WARM),
                "analogy": "A wind speedometer, not a flood meter.",
                "explanation": "Categories 1-5 by 1-minute sustained wind: 74, 96, 111, 130, 157 mph. Major means Category 3 or higher. Surge, rain and size are not included.",
                "why": "Use wind only, even if older tests mention pressure.",
            },
        ],
    },
    # ------------------------------------------------------------------ 19
    {
        "unit": 5,
        "name": "Meteorology: Storm Surge & Hurricane Hazards",
        "description": "How storm surge forms, what controls its height, storm tide and inundation calculations, SLOSH, and the ranking of hurricane hazards by deaths.",
        "goals": [
            "Define storm surge, storm tide and inundation and calculate each.",
            "List the factors that raise surge.",
            "Distinguish surge from tide and tsunami.",
            "Rank the hurricane hazards by cause of death.",
        ],
        "sections": [
            {
                "heading": "What surge is and what controls it",
                "body": (
                    "STORM SURGE is the rise of seawater above the normal tide caused by a storm. Most of it is WIND STRESS pushing "
                    "water toward the coast; a smaller part is the LOW PRESSURE (the inverse barometer effect, about 1 cm of "
                    "rise per hPa of pressure drop). STORM TIDE = surge + astronomical tide. INUNDATION is the depth of water "
                    "above the ground: storm tide minus ground elevation.\n\n"
                    "Pressure example: a 950 hPa center with 1013 hPa around it is a 63 hPa drop, about 63 cm (2 ft) of rise; real "
                    "surges of 10-20 ft or more come mostly from wind.\n\n"
                    "Tide and inundation example: an 8 ft surge at a 2 ft high tide gives a 10 ft storm tide; a house on 4 ft "
                    "ground sees 6 ft of water. At a low tide of -1 ft the storm tide would be 7 ft and the water 3 ft deep.\n\n"
                    "WHAT RAISES SURGE:\n"
                    "• Stronger wind (stress grows roughly with the square of wind speed) and a LARGER wind field (Sandy, Ike, "
                    "Katrina).\n"
                    "• Approach PERPENDICULAR to the coast, with the coast on the storm's RIGHT side. On the left side winds can "
                    "push water away (negative surge: Tampa Bay drained in Ian).\n"
                    "• Forward speed: fast storms raise open-coast surge; slow storms prolong flooding in bays.\n"
                    "• A shallow, gently sloping continental SHELF (water cannot escape below); a steep shelf lets it escape.\n"
                    "• Concave bays and funnel-shaped estuaries focus water; headlands spread it.\n"
                    "• Landfall at HIGH or spring tide.\n"
                    "• Lower central pressure. Breaking waves add setup and battering on top.\n\n"
                    "The Gulf Coast and Louisiana are especially vulnerable: a wide shallow shelf, low and sinking land, lost "
                    "wetlands and funnel-shaped bays. The highest U.S. surge on record was about 28 ft at Pass Christian, "
                    "Mississippi, in Katrina (2005). NOAA's SLOSH model (Sea, Lake and Overland Surges from Hurricanes) computes "
                    "surge for a track, size and intensity on grids for each coast; thousands of runs draw evacuation zones."
                ),
                "infographic": "storm_surge",
            },
            {
                "heading": "Surge versus tide versus tsunami, and the deaths",
                "body": (
                    "A TIDE is the regular twice-daily rise and fall from the Moon and Sun. A STORM SURGE is a weather-driven "
                    "rise lasting hours. A TSUNAMI is a set of very long waves from a sudden displacement of the ocean "
                    "(earthquake, landslide, volcano), unrelated to weather, crossing oceans at jetliner speed. A small "
                    "METEOTSUNAMI can be driven by a squall line's pressure jump. None is long-term sea-level rise; a "
                    "hurricane does not raise global sea level.\n\n"
                    "HAZARDS AND DEATHS: a study of U.S. Atlantic tropical cyclone deaths from 1963 to 2012 found about half of "
                    "direct deaths from storm surge, about a quarter from inland rain flooding (often in vehicles), the rest "
                    "from surf and rip currents, boating, wind and tornadoes; water caused about 90 percent. In recent years with "
                    "fewer catastrophic-surge landfalls, freshwater flooding and rip currents have led. The NHC message: "
                    "'Run from water, hide from wind.'\n\n"
                    "Pitfall: 'Which hazard kills most?' For U.S. hurricanes historically, storm surge (or 'water'); for a "
                    "specific slow or inland storm (Harvey, Florence, Helene), freshwater flooding. Surge can arrive before the "
                    "wind. Wind damage is greatest on the right side; tornadoes in outer bands; hail is rare. Hurricane "
                    "preparedness actions are covered in Unit 6."
                ),
            },
        ],
        "word_bank": [
            ("Storm surge", "The rise of sea level above the normal tide caused by a storm."),
            ("Storm tide", "Storm surge plus the astronomical tide."),
            ("Inundation", "The depth of water above ground: storm tide minus ground elevation."),
            ("Inverse barometer effect", "About 1 cm of sea-level rise per hPa of pressure drop."),
            ("Continental shelf", "The shallow sea floor near the coast; a wide shelf raises surge."),
            ("Negative surge", "Water pushed away from the coast by offshore winds."),
            ("SLOSH", "NOAA's storm surge model."),
            ("Tsunami", "Long ocean waves from an earthquake or landslide; not weather."),
            ("Meteotsunami", "A small tsunami-like wave driven by a pressure jump."),
            ("Wave setup", "Extra water-level rise from breaking waves."),
        ],
        "key_facts": [
            "Storm tide = surge + tide. Inundation = storm tide - ground elevation. 8 + 2 = 10 ft; 10 - 4 = 6 ft.",
            "Pressure part about 1 cm per hPa. Wind stress makes most of the surge.",
            "More surge: strong and large storm, perpendicular landfall, right side, shallow shelf, bays, high tide.",
            "Highest U.S. surge: about 28 ft, Katrina, 2005 (Pass Christian, MS).",
            "Deaths: surge about half historically; rain flooding about a quarter; water about 90%.",
            "Tide, surge, tsunami are different. SLOSH models surge.",
        ],
        "quick_check": [
            ("Surge is 9 ft, tide is 1 ft and ground is 3 ft. How deep is the water?", "7 ft above the ground (9 + 1 - 3)."),
            ("How much rise does a 40 hPa pressure drop add?", "About 40 cm."),
            ("Which side of a hurricane has the highest surge in the Northern Hemisphere?", "The right side relative to the storm's motion."),
            ("Is a storm surge the same as a tsunami?", "No: surge is weather-driven; a tsunami comes from a sudden ocean displacement."),
            ("What model does NOAA use to forecast surge?", "SLOSH."),
        ],
        "cards": [
            {
                "term": "Storm surge",
                "badge": ("SURGE", "wind pushes water", BLUE),
                "analogy": "A giant bulldozer of water pushed ashore by wind.",
                "explanation": "A rise above the normal tide, mostly from wind stress with a small contribution from low pressure (about 1 cm per hPa).",
                "why": "Historically the leading cause of hurricane deaths.",
            },
            {
                "term": "Storm tide and inundation",
                "badge": ("TIDE", "+ surge", GOLD),
                "analogy": "A staircase of levels: tide, then surge, then the ground.",
                "explanation": "Storm tide is surge plus the astronomical tide. Inundation is storm tide minus the ground elevation.",
                "why": "A common calculation.",
            },
            {
                "term": "Surge height factors",
                "badge": ("FACTORS", "shelf, bay, size", WARM),
                "analogy": "Shallow bathtub, funnel and a strong push.",
                "explanation": "Big strong storms, perpendicular landfall on the right side, shallow shelves, funnel-shaped bays and high tide raise surge.",
                "why": "Explains why the Gulf Coast is so exposed.",
            },
            {
                "term": "SLOSH",
                "badge": ("SLOSH", "surge model", PURPLE),
                "analogy": "A flight simulator for storm surge.",
                "explanation": "NOAA's model computes surge from storm track, size and intensity on coastal grids; thousands of runs draw evacuation zones.",
                "why": "The tool behind surge maps and evacuation planning.",
            },
            {
                "term": "Surge vs. tide vs. tsunami",
                "badge": ("3 WAVES", "different causes", ICE),
                "analogy": "Moon, wind, earthquake: three different pushers.",
                "explanation": "Tide: Moon and Sun, twice daily. Surge: storm wind and pressure. Tsunami: sudden seafloor displacement.",
                "why": "A classic matching trap.",
            },
        ],
    },
    # ------------------------------------------------------------------ 20
    {
        "unit": 5,
        "name": "Meteorology: Severe Winter Storms",
        "description": "Blizzards and snow squalls, nor'easters and bomb cyclones, lake-effect snow, ice storms, snow-to-liquid ratio, wind chill and cold injuries, and winter alert products.",
        "goals": [
            "State the blizzard criteria and describe snow squalls and thundersnow.",
            "Explain why nor'easters intensify and what a bomb cyclone is.",
            "Apply the lake-effect temperature rule and name the snowbelts.",
            "Calculate snow depth from liquid and wind chill from a table.",
        ],
        "sections": [
            {
                "heading": "Blizzards, squalls and nor'easters",
                "body": (
                    "Every winter storm needs COLD AIR, MOISTURE and LIFT. Because cold air holds little vapor, the heaviest "
                    "snowfalls usually come near 25-30 F; very cold air gives light fluffy snow unless a warm lake supplies "
                    "moisture. It is never truly 'too cold to snow'.\n\n"
                    "BLIZZARD (NWS): sustained wind or frequent gusts of 35 mph or more, with falling or blowing snow cutting "
                    "visibility under 1/4 mile, for 3 hours or more. Snow amount and temperature are not part of the definition; "
                    "a GROUND BLIZZARD has strong wind lifting snow already on the ground, so a warning can be issued with no "
                    "snow falling. A 2 ft snowfall with light wind is a heavy snowstorm, not a blizzard. They are most common on "
                    "the northern Plains behind Colorado lows and Alberta clippers.\n\n"
                    "SNOW SQUALL: a short (often 30-60 minute), intense burst of snow with gusty wind, near-zero visibility "
                    "and a sharp temperature fall that flash-freezes roads, usually with an Arctic front. Deceptively little "
                    "accumulation but many highway pileups. Snow Squall Warnings (polygons, phone alerts) began in 2018. "
                    "THUNDERSNOW: thunder with snow, in intense lake-effect bands and cyclone comma heads, signalling 2-3+ inches "
                    "per hour; snow muffles the thunder.\n\n"
                    "NOR'EASTER: a mid-latitude cyclone moving northeast along or off the East Coast; northeast winds ahead of "
                    "it bring the name; October to April. Boston is the classic city. WHY THEY DEEPEN: the sharp contrast between "
                    "cold continental air and the warm Gulf Stream, an approaching upper trough (divergence aloft), Gulf Stream "
                    "heat and moisture adding latent heat, and a cold high over eastern Canada that dams cold air against the "
                    "Appalachians and tightens the gradient. A track over the BENCHMARK (40N, 70W) gives big Northeast snow; an "
                    "inland track gives rain at the coast. Some form in the Gulf (Storm of the Century, 1993) or as secondary "
                    "lows off the mid-Atlantic. Hazards: heavy snow, coastal flooding over several tide cycles, erosion, wind. "
                    "A nor'easter is cold-core with fronts, not tropical.\n\n"
                    "BOMB CYCLONE: central pressure falls at least 24 hPa in 24 hours (at 60N), scaled by sin(latitude)/sin(60). "
                    "At 40N the threshold is 24 x 0.643 / 0.866 = about 17.8 hPa; 24 hPa per 24 h at 60N is 1 bergeron. A fall of "
                    "20 hPa at 40N is 1.1 bergerons: a bomb. Many tests simply use 24 mb in 24 hours.\n\n"
                    "Alberta clippers (fast, dry, 1-6 in snow, then Arctic air) and Panhandle hooks (heavy snow northwest, ice in "
                    "the middle, severe storms in the warm sector) are drawn in the cyclone chapter. NESIS rates Northeast "
                    "snowstorms 1 (Notable) to 5 (Extreme); RSI covers six regions."
                ),
                "infographic": "winter_numbers",
            },
            {
                "heading": "Lake-effect snow",
                "body": (
                    "Cold, dry air blows across a large, warm, unfrozen lake. The lake heats the bottom of the air and adds "
                    "vapor, making it strongly unstable; convective bands form, then land friction (convergence) and hills "
                    "(orographic lift) squeeze out the snow on the DOWNWIND shore.\n\n"
                    "• TEMPERATURE: lake surface minus 850 hPa temperature of about 13 C or more. Larger difference means "
                    "taller clouds and heavier snow.\n"
                    "• FETCH: at least about 100 km of open water along the wind; wind along a lake's long axis makes the "
                    "most intense single bands.\n"
                    "• STEADY WIND DIRECTION: under about 30 degrees of shear to 700 hPa keeps a band over the same towns.\n"
                    "• OPEN WATER: ice cuts off heat and moisture.\n"
                    "• A high inversion (1-2 km or more) and rising terrain help.\n\n"
                    "Worked example: Lake Erie at 8 C with -12 C at 850 hPa gives 20 C, well above 13: an intense band near "
                    "Buffalo for a WSW wind along the lake. With -3 C aloft the difference is 11 C: too small.\n\n"
                    "SNOWBELTS lie on the east and southeast shores: Keweenaw Peninsula (Lake Superior), western Lower Michigan, "
                    "northeast Ohio, northwest Pennsylvania and the Buffalo Southtowns (Erie), and the Tug Hill Plateau east of "
                    "Lake Ontario (over 200 in a year). Bands drop 2-5 in per hour. Season: late October to February, peaking "
                    "in late fall when lakes are warm and Arctic air arrives; shallow Erie freezes first, deep Superior and "
                    "Ontario rarely freeze. Related: lake-enhanced snow (a synoptic storm gets a lake boost), the Great Salt "
                    "Lake, and ocean-effect snow (Cape Cod, Sea of Japan). A warmer lake or colder air increases snow; warmer "
                    "air or ice cover reduces it. Lake-effect bands are mesoscale convective bands, not lows."
                ),
                "infographic": "lake_effect",
            },
            {
                "heading": "Ice storms, snow ratio, wind chill and alerts",
                "body": (
                    "ICE STORM: a warm layer aloft (above 0 C) fully melts snow and a shallow subfreezing layer at the surface "
                    "supercools the drops, which freeze on contact into clear glaze. (A deep cold layer gives sleet instead.) "
                    "Cold-air damming east of the Appalachians makes the Carolinas, Virginia and Georgia prone; so are the "
                    "southern Plains and Ohio Valley. Impacts: a few hundredths of an inch makes roads treacherous; about 1/4 inch "
                    "(the usual Ice Storm Warning criterion) breaks branches and lines; 1/2 to 1 inch or more brings down "
                    "trees, poles and towers with outages for weeks. The SPIA index rates ice damage 0 to 5. The January 1998 "
                    "storm hit Quebec, Ontario, northern New York and New England.\n\n"
                    "SNOW-TO-LIQUID RATIO (SLR): depth = liquid equivalent x ratio. The classic 10:1 is a rule of thumb; the U.S. "
                    "average is about 12-13:1; wet snow near 0 C is 5-8:1; cold fluffy dendritic snow 15-30:1. 0.8 in of liquid: "
                    "8 in at 10:1, 12 in at 15:1, 5 in at 6:1. Wet snow weighs as much as the fluff, so it collapses roofs.\n\n"
                    "WIND CHILL (NWS 2001 formula): WC = 35.74 + 0.6215 T - 35.75 V^0.16 + 0.4275 T V^0.16 (T in F, V in mph); "
                    "defined for T of 50 F or less and V above 3 mph; temperature and wind only (no humidity or sun). 0 F with "
                    "55 mph gives about -32 F. On the NWS chart, frostbite can occur in about 30 minutes at wind chills near -20 F, in 10 minutes "
                    "near -35 F, and in 5 minutes or less at colder values; the exact time also depends on wind speed. Wind chill does not cool objects below the air temperature. FROSTBITE: "
                    "numb, white or waxy skin; rewarm gently, do not rub. HYPOTHERMIA: core below 95 F (35 C); shivering, "
                    "confusion; warm the center of the body. Most winter-storm deaths are indirect: vehicle crashes, heart "
                    "attacks while shoveling, carbon monoxide from generators, fires and exposure.\n\n"
                    "ALERTS: Winter Storm Watch (12-48 h ahead) and Warning; Winter Weather Advisory; Blizzard, Ice Storm and Snow "
                    "Squall Warnings; Lake Effect Snow Warning or Advisory. Since October 2024 EXTREME COLD Watch and Warning and "
                    "COLD WEATHER ADVISORY replaced the Wind Chill alerts (older tests use the old names)."
                ),
            },
        ],
        "word_bank": [
            ("Blizzard", "35 mph wind and under 1/4 mile visibility in snow for 3 hours or more."),
            ("Ground blizzard", "Strong wind drifting snow already on the ground."),
            ("Snow squall", "A brief intense burst of snow with whiteout and flash freeze."),
            ("Thundersnow", "Thunder during snowfall; signals very heavy snow rates."),
            ("Nor'easter", "A strong East Coast cyclone with northeast onshore winds."),
            ("Bomb cyclone", "A low that deepens 24 hPa in 24 hours (scaled by latitude)."),
            ("Benchmark", "40N, 70W; a track over it gives big Northeast snow."),
            ("Lake-effect snow", "Snow downwind of a warm lake when cold air crosses it."),
            ("Fetch", "Distance wind travels over open water."),
            ("Snowbelt", "A downwind region with heavy lake-effect snow."),
            ("Freezing rain", "Rain that freezes on contact; the ice storm maker."),
            ("Snow-to-liquid ratio", "Snow depth divided by its liquid equivalent."),
            ("Wind chill", "The cold felt on skin from air temperature and wind."),
            ("Hypothermia", "Core body temperature below 95 F."),
        ],
        "key_facts": [
            "Blizzard: 35 mph + under 1/4 mi visibility, 3 h. Not about snow depth or temperature. Ground blizzard counts.",
            "Nor'easter: cold contrast + Gulf Stream + upper trough + cold high. Bomb: 24 hPa in 24 h at 60N; 17.8 hPa at 40N.",
            "Lake-effect: lake minus 850 hPa temperature of 13 C or more, 100 km fetch, steady wind, open water. East and southeast shores.",
            "Ice storm: warm layer aloft + shallow cold layer. 1/4 in ice warning; 1/2-1 in brings down trees and poles.",
            "SLR average 12-13:1; wet 5-8:1; fluffy 15-30:1. Depth = liquid x ratio.",
            "Wind chill depends only on temperature and wind. 0 F with 55 mph = -32 F. Extreme Cold alerts replaced Wind Chill alerts in Oct 2024.",
        ],
        "quick_check": [
            ("Can there be a blizzard with no snow falling?", "Yes: a ground blizzard with strong wind and low visibility from blowing snow qualifies."),
            ("Lake at 6 C, 850 hPa temperature -10 C. Lake-effect snow likely?", "Yes: 16 C is above the 13 C threshold."),
            ("Which side of the lake gets the snow?", "The downwind side, usually east and southeast."),
            ("What is the snow depth from 0.5 in of liquid at 15:1?", "7.5 in."),
            ("What does wind chill ignore?", "Humidity and sunshine."),
        ],
        "cards": [
            {
                "term": "Blizzard",
                "badge": ("BLIZZARD", "35 mph | 1/4 mi", COLD),
                "analogy": "A whiteout defined by wind and visibility, not by snow depth.",
                "explanation": "Wind 35 mph or more with visibility under 1/4 mile in falling or blowing snow for at least 3 hours.",
                "why": "A classic trap: a big snowfall alone is not a blizzard.",
            },
            {
                "term": "Nor'easter and bomb cyclone",
                "badge": ("BOMB", "24 hPa / 24 h", WARM),
                "analogy": "A storm that explodes over the warm Gulf Stream.",
                "explanation": "Cold air meets the Gulf Stream under an upper trough. Bomb: pressure drop of 24 hPa in 24 hours at 60N, scaled by sin(latitude).",
                "why": "Frequent calculation and definition.",
            },
            {
                "term": "Lake-effect snow",
                "badge": ("LAKE", "13 C rule", ICE),
                "analogy": "A pot of warm water steaming in a cold kitchen.",
                "explanation": "Cold air over a warm unfrozen lake becomes unstable; snow falls on the downwind shore when lake minus 850 hPa temperature is 13 C or more.",
                "why": "A tests staple, including the warmer-lake pitfall.",
            },
            {
                "term": "Ice storm",
                "badge": ("ICE", "freezing rain", PURPLE),
                "analogy": "A glaze of clear ice sealing everything.",
                "explanation": "A deep warm layer aloft melts snow and a shallow freezing layer at the ground freezes drops on contact. A quarter inch of ice is a warning criterion.",
                "why": "Profiles and impacts on every test.",
            },
            {
                "term": "Snow-to-liquid ratio",
                "badge": ("SLR", "12:1 average", GREEN),
                "analogy": "How fluffy your snow is.",
                "explanation": "Depth equals liquid times ratio. Wet snow 5-8:1; fluffy snow 15-30:1; the average is about 12-13:1.",
                "why": "Used in snowfall forecasts and roof loads.",
            },
            {
                "term": "Wind chill",
                "badge": ("WC", "temp + wind", BLUE),
                "analogy": "How fast the wind steals heat from your face.",
                "explanation": "A temperature the skin feels, from air temperature and wind speed only. Not humidity, not sunlight. Frostbite risk climbs below about -20 F wind chill.",
                "why": "Know the formula inputs and the 2024 alert renaming.",
            },
        ],
    },
    # ------------------------------------------------------------------ 21
    {
        "unit": 5,
        "name": "Meteorology: Droughts, Heat Waves & Fire Weather",
        "description": "Kinds and measures of drought, causes and effects, heat domes and the heat index, heat illness, the urban heat island, and fire weather with Red Flag Warnings.",
        "goals": [
            "Compare the four kinds of drought and read the Drought Monitor categories.",
            "Explain how a persistent ridge causes drought and heat waves.",
            "Read the heat index and heat alert categories.",
            "Describe fire weather conditions and NWS fire products.",
        ],
        "sections": [
            {
                "heading": "Drought",
                "body": (
                    "A DROUGHT is a prolonged shortage of water compared with normal for that place (10 inches of rain is normal "
                    "in Phoenix and a disaster in Iowa). Four kinds, each lagging the one before: METEOROLOGICAL (low "
                    "precipitation), AGRICULTURAL (low soil moisture), HYDROLOGICAL (low streams, reservoirs and groundwater) and "
                    "SOCIOECONOMIC (shortage affects supply and demand).\n\n"
                    "CAUSES: persistent ridges and blocking highs (sinking, warming air; the storm track goes around); "
                    "subtropical highs and the sinking branch of the Hadley cell; ENSO and ocean patterns (La Nina often dries "
                    "the southern U.S.; El Nino dries Indonesia, Australia, southern Africa, India and the Ohio Valley and "
                    "Pacific Northwest in winter); rain shadows; and a LAND-SURFACE FEEDBACK (dry soil evaporates less, so more "
                    "sunlight heats the air and strengthens the ridge). A FLASH DROUGHT develops in weeks (central U.S., summer "
                    "2012).\n\n"
                    "MEASURES: the U.S. DROUGHT MONITOR is a weekly map (Thursdays) from the National Drought Mitigation "
                    "Center, USDA and NOAA: D0 abnormally dry (21st-30th percentile), D1 moderate (11th-20th), D2 severe "
                    "(6th-10th), D3 extreme (3rd-5th), D4 exceptional (0-2nd). S marks short-term (agricultural) and L "
                    "long-term (hydrological) impacts. The PALMER DROUGHT SEVERITY INDEX (1965) uses a running water balance; "
                    "0 is normal, -4 or below is extreme drought; it responds over months. The STANDARDIZED PRECIPITATION INDEX "
                    "(SPI) compares precipitation alone over any window.\n\n"
                    "One rainstorm does not end a drought: dry ground sheds the rain (flash floods) and aquifers and reservoirs "
                    "need sustained above-normal precipitation. Effects: crop and livestock losses, wildfire, water "
                    "restrictions, dust storms (the Dust Bowl), falling river levels, land subsidence from groundwater pumping."
                ),
            },
            {
                "heading": "Heat waves and the heat index",
                "body": (
                    "A HEAT WAVE is abnormally hot weather lasting two or more days, often humid. There is no national threshold; "
                    "the NWS uses local heat index criteria. Heat is the leading weather-related killer in the U.S. over "
                    "recent decades. Hot nights are the most dangerous part.\n\n"
                    "HEAT DOME: a strong, stationary ridge (high 500 hPa heights), often in a blocking pattern. Under it air "
                    "sinks and warms, skies are clear, winds are light, a cap stops storms, and dry soils add heat; storms ride "
                    "its edge ('ring of fire'). Examples: Chicago 1995 (humid, more than 700 deaths), Europe 2003 (tens of "
                    "thousands), the Pacific Northwest, June 2021 (Portland 116 F; Lytton, BC, 121 F, Canada's record).\n\n"
                    "HEAT INDEX: apparent temperature from temperature and relative humidity, for a person walking in shade "
                    "in light wind (full sun can add up to about 15 F). Categories: CAUTION 80-90 F; EXTREME CAUTION 90-103 F; "
                    "DANGER 103-124 F; EXTREME DANGER 125 F or more. Example: 96 F at 60 percent RH is about 116 F: danger. "
                    "Humidity slows sweat evaporation. Related: WBGT (adds sun and wind; military and athletics) and NWS "
                    "HeatRisk (levels 0-4, also considers how unusual the heat is).\n\n"
                    "URBAN HEAT ISLAND: cities are warmer, especially on calm clear nights, from low-albedo pavement and roofs, "
                    "little vegetation (less evaporative cooling), urban canyons trapping longwave radiation, and waste heat.\n\n"
                    "HEAT ILLNESS: HEAT CRAMPS (muscle spasms: rest, cool place, fluids); HEAT EXHAUSTION (heavy sweating, cool "
                    "pale clammy skin, fast weak pulse, nausea, dizziness: cool place, loosen clothing, sip water); HEATSTROKE "
                    "(body temperature 103 F or higher, hot red dry or damp skin, confusion: call 911, cool the body, no fluids by "
                    "mouth). A closed car heats about 20 F in 10 minutes. ALERTS: Heat Advisory; Extreme Heat Watch and "
                    "Warning (replaced 'Excessive Heat' on March 4, 2025).\n\n"
                    "PITFALL: a heat wave is days to weeks of temperature; a drought is months to years of water shortage. They "
                    "often share a ridge but are not the same."
                ),
                "infographic": "heat_drought",
            },
            {
                "heading": "Fire weather",
                "body": (
                    "Drought and heat dry vegetation. Wildfires spread fastest when strong gusty WIND, low RELATIVE HUMIDITY and "
                    "dry FUELS line up (fine fuels such as grass dry within hours). Classic patterns: downslope winds (Santa Ana, "
                    "Chinook), gusty dry air behind a dry cold front, and DRY THUNDERSTORMS (high-based storms whose rain evaporates "
                    "as virga while lightning starts fires and outflow fans them).\n\n"
                    "NWS PRODUCTS: FIRE WEATHER WATCH (Red Flag conditions possible, about 12-72 hours ahead) and RED FLAG WARNING "
                    "(conditions occurring or imminent, within about 24-48 hours). Criteria are LOCAL, set by each forecast "
                    "office with fire agencies, and always require critically dry fuels. Example (one office): gusts of 25 mph "
                    "or more with RH of 15 percent or less for 3 hours, or widespread dry thunderstorms. The SPC issues "
                    "national fire weather outlooks (elevated, critical, extremely critical) for days 1-8. Humans start about "
                    "85 percent of U.S. wildfires, but lightning fires burn a large share of acreage. After a fire the burn "
                    "scar sheds rain, so modest rain can cause flash floods and debris flows."
                ),
            },
        ],
        "word_bank": [
            ("Meteorological drought", "Precipitation well below normal for an extended time."),
            ("Agricultural drought", "Soil moisture too low for crops."),
            ("Hydrological drought", "Low streamflow, reservoirs and groundwater."),
            ("Flash drought", "A drought that develops in weeks."),
            ("Drought Monitor", "The weekly U.S. map of D0-D4 drought categories."),
            ("Palmer index (PDSI)", "A soil-moisture drought index; 0 normal, -4 extreme."),
            ("SPI", "Standardized Precipitation Index: precipitation compared with history."),
            ("Heat dome", "A strong stationary ridge that traps heat."),
            ("Heat index", "How hot it feels from temperature and humidity."),
            ("Urban heat island", "A city warmer than its surroundings, mostly at night."),
            ("Heatstroke", "Body temperature 103 F or higher with confusion; call 911."),
            ("Red Flag Warning", "Weather and dry fuels make extreme fire behavior likely."),
            ("Dry lightning", "Lightning from storms whose rain evaporates before reaching the ground."),
        ],
        "key_facts": [
            "Drought types: meteorological, agricultural, hydrological, socioeconomic. Drought Monitor D0-D4; Palmer 0 normal, -4 extreme.",
            "Causes: persistent ridge, subtropical high, La Nina in the South, rain shadow, dry-soil feedback. Flash drought: weeks.",
            "Heat index: 80-90 caution, 90-103 extreme caution, 103-124 danger, 125+ extreme danger. 96 F at 60% = 116 F.",
            "Heat dome: sinking air, clear skies, light wind, cap. Cities: urban heat island. Heat is the top weather killer long term.",
            "Heatstroke: 103 F, confusion, call 911. Extreme Heat Warning replaced Excessive Heat (Mar 2025).",
            "Red Flag: strong wind, low RH, dry fuels; criteria local. Watch 12-72 h ahead.",
        ],
        "quick_check": [
            ("Which kind of drought lags the others and shows in reservoirs?", "Hydrological drought."),
            ("What heat index is 'danger'?", "103 to 124 F."),
            ("What three things make a Red Flag day?", "Strong wind, low relative humidity and dry fuels."),
            ("Why does a heat dome stay hot?", "Sinking air warms by compression, skies stay clear, wind is light and a cap stops storms."),
            ("Do the Palmer and Drought Monitor use the same scale?", "No: Palmer is 0 normal to -4 extreme; the Monitor uses D0 to D4."),
        ],
        "cards": [
            {
                "term": "Four kinds of drought",
                "badge": ("DROUGHT", "4 kinds", WARM),
                "analogy": "A shortage that works its way down a chain: rain, soil, rivers, people.",
                "explanation": "Meteorological, agricultural, hydrological and socioeconomic. Hydrological drought lags the rain deficit and ends long after the rain returns.",
                "why": "A standard definitions question.",
            },
            {
                "term": "U.S. Drought Monitor",
                "badge": ("D0-D4", "weekly", GOLD),
                "analogy": "A weekly weather report card for dryness.",
                "explanation": "D0 abnormally dry, D1 moderate, D2 severe, D3 extreme, D4 exceptional, with percentile rarity. Palmer: 0 normal, -4 extreme.",
                "why": "Matching categories is easy points.",
            },
            {
                "term": "Heat dome",
                "badge": ("DOME", "blocking ridge", RED),
                "analogy": "A lid on a pot.",
                "explanation": "A strong stationary ridge where air sinks and warms, skies are clear and winds light. Brings heat waves, drought and wildfire danger.",
                "why": "The pattern behind most extreme heat.",
            },
            {
                "term": "Heat index",
                "badge": ("HI", "temp + RH", COLD),
                "analogy": "A sweaty day that feels hotter than the thermometer.",
                "explanation": "How hot it feels from temperature and humidity: caution 80-90, extreme caution 90-103, danger 103-124, extreme danger 125 F or more.",
                "why": "A very common table lookup.",
            },
            {
                "term": "Heat illness",
                "badge": ("HEAT", "stroke = 911", PURPLE),
                "analogy": "A body's cooling system failing in stages.",
                "explanation": "Cramps, exhaustion (cool clammy skin), heatstroke (103 F or more, confusion). Heatstroke needs 911 and rapid cooling.",
                "why": "Know the signs and the response.",
            },
            {
                "term": "Red Flag Warning",
                "badge": ("RED FLAG", "fire weather", GREEN),
                "analogy": "A fire-danger siren for the weather side.",
                "explanation": "Strong wind, low humidity and critically dry fuels make extreme fire behavior likely. Criteria are set locally; a Fire Weather Watch comes 12-72 hours ahead.",
                "why": "A frequent warning-type question.",
            },
        ],
    },
]
