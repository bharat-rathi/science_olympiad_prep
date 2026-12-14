"""Unit 6 -- Test Day: hazards by storm type, the alert system, protective
actions, the closed-list historic hurricanes, other historic events, and
common pitfalls with how tournaments test this event. Same lesson-chapter
format as lessons_unit1.py. Written in our own words from NOAA / NWS-style facts.
"""

from app.content.meteorology.svg import BLUE, COLD, GOLD, GREEN, ICE, PURPLE, RED, WARM

UNIT6 = [
    # ------------------------------------------------------------------ 22
    {
        "unit": 6,
        "name": "Meteorology: Hazards of Each Storm Type",
        "description": "What actually kills in each kind of storm, which NWS product warns of it, and how a tornado and a hurricane differ.",
        "goals": [
            "Name the leading cause of death for each major storm type.",
            "Match each hazard with the NWS product that warns of it.",
            "Compare a tornado with a hurricane in size, lifetime, cause and scale.",
        ],
        "sections": [
            {
                "heading": "Every storm has its own killer",
                "body": (
                    "The protective action depends on the hazard, so learn what causes the harm. SEVERE THUNDERSTORMS hurt "
                    "through large hail, straight-line wind, lightning, flash floods and the occasional tornado; the biggest "
                    "killers are lightning, flash floods and falling trees. TORNADOES kill through flying debris and "
                    "collapsing structures, and mobile homes are the weakest shelter. DOWNBURSTS and DERECHOS cause "
                    "widespread wind damage, mostly trees falling on homes and vehicles.\n\n"
                    "HURRICANES are dominated by water, not wind: storm surge on the coast, inland freshwater flooding, and "
                    "rip currents far from the center. BLIZZARDS and NOR'EASTERS kill through crashes, exposure and "
                    "overexertion; ICE STORMS add falls, carbon monoxide from misused heaters and cold during long outages. "
                    "LAKE-EFFECT bands and SNOW SQUALLS cause chain-reaction highway crashes in sudden whiteouts.\n\n"
                    "FLASH FLOODS and debris flows kill mainly people driving into flooded roads. HEAT is the top long-term "
                    "weather killer in the U.S., and heatstroke is the cause. EXTREME COLD kills through hypothermia. DUST "
                    "STORMS (haboobs) kill through zero-visibility crashes. DROUGHT kills indirectly, through wildfire, dust "
                    "and heat."
                ),
                "infographic": "hazard_matrix",
            },
            {
                "heading": "Tornado versus hurricane",
                "body": (
                    "A tornado is small (tens to hundreds of meters), short-lived (minutes), and comes from a rotating "
                    "supercell updraft in strong shear. It is rated after the fact by damage on the EF scale. A hurricane "
                    "is huge (hundreds of kilometers), lasts days to weeks, is a warm-core cyclone over warm ocean fed by "
                    "latent heat, and is rated by sustained wind on the Saffir-Simpson scale.\n\n"
                    "A hurricane has a calm EYE; a supercell has no eye, so waiting for a calm center in a severe "
                    "thunderstorm is a deadly mistake. Hurricanes and typhoons reach the lowest sea-level pressures of any "
                    "large storm (the strongest fall below 900 hPa). A tornado's core may drop about 100 hPa, but over "
                    "only a few hundred meters, too small to show on a weather map."
                ),
            },
        ],
        "word_bank": [
            ("Storm surge", "Water pushed onto land by a hurricane's wind; the leading hurricane killer."),
            ("Downburst", "A column of sinking air that spreads out as damaging straight-line wind."),
            ("Derecho", "A long-lived, widespread straight-line wind storm from a bow-shaped line of storms."),
            ("Haboob", "A wall of dust from a thunderstorm outflow."),
            ("Whiteout", "Snow so thick that visibility drops to nearly nothing."),
            ("Rip current", "A narrow, fast current that carries swimmers away from shore."),
            ("Debris flow", "A fast slurry of mud and rock after heavy rain, often on burned slopes."),
        ],
        "key_facts": [
            "Tornado deaths: flying debris and collapse, worst in mobile homes.",
            "Hurricane deaths: surge, inland flooding and rip currents far outnumber wind deaths.",
            "Flash flood deaths: mostly drivers. Heat: heatstroke, the top long-term weather killer.",
            "Lake-effect and snow-squall deaths: highway crashes.",
            "Tornado: minutes, EF scale, damage-rated. Hurricane: days, Saffir-Simpson, wind-rated.",
            "A supercell has no eye. A hurricane does.",
        ],
        "quick_check": [
            ("What is the leading hurricane killer?", "Water: storm surge, then inland flooding and rip currents."),
            ("Why are mobile homes dangerous in tornadoes?", "They are easily thrown or crushed by debris; leave for a sturdy building."),
            ("How is a tornado rated, and how is a hurricane rated?", "Tornado by damage on the EF scale; hurricane by sustained wind on Saffir-Simpson."),
            ("Why do lake-effect storms kill?", "Sudden whiteouts cause highway crashes."),
            ("Which has an eye, a hurricane or a supercell?", "A hurricane."),
        ],
        "cards": [
            {
                "term": "Hurricane water hazards",
                "badge": ("WATER", "kills most", BLUE),
                "analogy": "The wind breaks windows, but the sea takes the town.",
                "explanation": "Surge, inland flooding and rip currents cause most hurricane deaths, and none of them depend on the category alone.",
                "why": "A classic 'which is the deadliest' question.",
            },
            {
                "term": "Tornado vs hurricane",
                "badge": ("COMPARE", "size, time, scale", RED),
                "analogy": "A drill bit versus a bulldozer.",
                "explanation": "Tornado: tens to hundreds of meters, minutes, EF scale. Hurricane: hundreds of kilometers, days, Saffir-Simpson.",
                "why": "Compare-and-contrast items love this pair.",
            },
            {
                "term": "Derecho",
                "badge": ("DERECHO", "bow of wind", WARM),
                "analogy": "A rolling wall of wind rather than one funnel.",
                "explanation": "A widespread, long-lived straight-line wind storm whose main killers are falling trees.",
                "why": "Straight-line wind is not a tornado.",
            },
            {
                "term": "Lake-effect and squalls",
                "badge": ("WHITEOUT", "crashes", ICE),
                "analogy": "The road disappears in seconds.",
                "explanation": "Narrow heavy snow bands and brief snow squalls cause chain-reaction highway crashes.",
                "why": "Know the warning products for each.",
            },
            {
                "term": "Heat as a killer",
                "badge": ("HEAT", "long-term #1", GOLD),
                "analogy": "A slow storm that never shows on radar.",
                "explanation": "Heatstroke makes heat the top long-term weather killer in the U.S., especially on hot nights and in closed cars.",
                "why": "Surprises students who expect tornadoes.",
            },
            {
                "term": "Supercell has no eye",
                "badge": ("NO EYE", "keep going", PURPLE),
                "analogy": "There is no calm pocket to wait in.",
                "explanation": "Only hurricanes have an eye. Sheltering until a calm arrives during a severe storm is dangerous.",
                "why": "A frequent true-false.",
            },
        ],
    },
    # ------------------------------------------------------------------ 23
    {
        "unit": 6,
        "name": "Meteorology: The Alert System",
        "description": "Outlooks, watches, warnings and emergencies; who issues them; SPC risk categories; warning criteria; and reliable ways to receive an alert.",
        "goals": [
            "Order outlook, watch, warning and emergency, and say what each means.",
            "Say which center issues which product.",
            "Place the six SPC categories in order and state key warning criteria.",
            "Choose reliable alert channels.",
        ],
        "sections": [
            {
                "heading": "From outlook to emergency",
                "body": (
                    "An OUTLOOK looks days ahead. A WATCH says conditions are favorable for a hazard over a broad area, so "
                    "get ready. A WARNING says the hazard is happening or imminent near you, so act now. An ADVISORY covers a "
                    "less serious but still risky hazard. An EMERGENCY (tornado or flash flood) is the rare top level: a "
                    "confirmed, catastrophic threat to life in a populated area. A STATEMENT carries information or an update.\n\n"
                    "Tornado and severe-thunderstorm WATCHES come from the Storm Prediction Center and cover large areas for "
                    "several hours. Local forecast offices (about 120) issue the short-fused WARNINGS, drawn as storm-based "
                    "polygons, plus winter, heat and flood products. The National Hurricane Center issues hurricane, tropical "
                    "storm and storm surge watches (about 48 hours ahead) and warnings (about 36 hours ahead), and the "
                    "forecast cone, which shows where the center may go, not how big the storm or its impacts are.\n\n"
                    "Other centers: the Weather Prediction Center (surface maps, rainfall and winter outlooks) and the "
                    "Climate Prediction Center (6-10 and 8-14 day, seasonal and drought outlooks, ENSO). A Particularly "
                    "Dangerous Situation watch is added when strong to violent tornadoes or an intense derecho are expected."
                ),
                "infographic": "alert_ladder",
            },
            {
                "heading": "Categories, criteria and channels",
                "body": (
                    "SPC outlook categories rise from General Thunderstorms (TSTM), through Marginal, Slight, Enhanced and "
                    "Moderate, to High. The category describes expected coverage and intensity over a region, not whether "
                    "your town is hit; many deadly tornadoes have struck in Slight and Enhanced areas.\n\n"
                    "CRITERIA: a severe thunderstorm has hail of 1 inch or more and/or winds of 58 mph (50 kt) or more. A "
                    "tornado warning needs a tornado reported or indicated by radar. A hurricane warning means winds of "
                    "74 mph or more are expected; a tropical storm warning 39 to 73 mph. A blizzard warning needs winds of "
                    "35 mph or more with visibility under 1/4 mile for 3 hours. An extreme wind warning means sustained "
                    "winds of 115 mph or more within about an hour. Tornado warning lead time averages roughly 8 to 13 "
                    "minutes. Impact tags help: a destructive severe thunderstorm warning (80 mph or 2.75 in hail) triggers "
                    "phone alerts.\n\n"
                    "RELIABLE CHANNELS: NOAA Weather Radio (SAME lets it alert only for your county, and it works through "
                    "power and cell outages), Wireless Emergency Alerts on phones, broadcast media and official NWS "
                    "sources. Sirens are meant for people outdoors. Have two ways to be warned, one that wakes you at night. "
                    "A heat index or a single model run is not an alert."
                ),
            },
        ],
        "word_bank": [
            ("Watch", "Conditions favor the hazard; be prepared."),
            ("Warning", "The hazard is occurring or imminent; act now."),
            ("Advisory", "A less serious hazard that still causes inconvenience or risk."),
            ("Emergency", "A confirmed, catastrophic threat in a populated area."),
            ("SPC", "Storm Prediction Center; outlooks and tornado and severe thunderstorm watches."),
            ("NHC", "National Hurricane Center; tropical watches, warnings and the cone."),
            ("WEA", "Wireless Emergency Alerts pushed to phones in a warned area."),
            ("SAME", "Specific Area Message Encoding; lets a weather radio alert for one county."),
            ("PDS", "Particularly Dangerous Situation wording on a rare high-end watch."),
        ],
        "key_facts": [
            "Outlook, then watch, then warning, then emergency.",
            "SPC: outlooks and tornado and severe thunderstorm watches. Local offices: warnings.",
            "SPC categories: TSTM, Marginal, Slight, Enhanced, Moderate, High.",
            "Severe: 1 in hail, 58 mph wind, or a tornado. Lightning does not count.",
            "Hurricane watch 48 h, warning 36 h. Tropical storm warning 39-73 mph.",
            "Blizzard: 35 mph, visibility under 1/4 mile, 3 hours.",
            "Alert channels: NOAA Weather Radio, WEA, sirens, broadcasters. A heat index is not one.",
        ],
        "quick_check": [
            ("What center issues a tornado watch?", "The Storm Prediction Center."),
            ("What is the difference between a watch and a warning?", "A watch means conditions are favorable; a warning means it is happening or imminent."),
            ("Put the SPC categories in order from lowest to highest.", "TSTM, Marginal, Slight, Enhanced, Moderate, High."),
            ("What are the criteria for a severe thunderstorm warning?", "Hail 1 inch or larger and/or winds of 58 mph or more."),
            ("What does the forecast cone show?", "The probable track of the center, not the size or impacts of the storm."),
        ],
        "cards": [
            {
                "term": "Watch vs warning",
                "badge": ("WATCH", "vs WARNING", GOLD),
                "analogy": "Ingredients on the counter versus the cake in the oven.",
                "explanation": "A watch means conditions are favorable over a broad area. A warning means it is happening or imminent near you.",
                "why": "The single most-tested alert distinction.",
            },
            {
                "term": "SPC outlook categories",
                "badge": ("SPC", "TSTM to HIGH", GREEN),
                "analogy": "A color-coded coverage guess, not a street-level promise.",
                "explanation": "General, Marginal, Slight, Enhanced, Moderate, High. Many deadly tornadoes strike in Slight or Enhanced areas.",
                "why": "Ordering and meaning questions.",
            },
            {
                "term": "Who issues what",
                "badge": ("WHO", "SPC, NHC, WFO", COLD),
                "analogy": "Different desks in one newsroom.",
                "explanation": "SPC makes outlooks and watches; local offices make short-fused warnings; NHC handles tropical products; CPC the long-range outlooks.",
                "why": "A matching question on most tests.",
            },
            {
                "term": "Severe criteria",
                "badge": ("SEVERE", "1 in / 58 mph", RED),
                "analogy": "A threshold, not a feeling.",
                "explanation": "Hail 1 inch or larger, winds 58 mph or more, or a tornado. Lightning and heavy rain alone do not qualify.",
                "why": "Frequent true-false.",
            },
            {
                "term": "Emergency vs warning",
                "badge": ("EMERGENCY", "rare top level", PURPLE),
                "analogy": "A warning with a siren inside it.",
                "explanation": "A tornado or flash flood emergency is issued when a catastrophic threat is confirmed in a populated area.",
                "why": "Tests the top of the ladder.",
            },
            {
                "term": "Alert channels",
                "badge": ("ALERT", "radio, WEA", WARM),
                "analogy": "Two smoke alarms, one by the bed.",
                "explanation": "NOAA Weather Radio with SAME, phone WEA, sirens and broadcasters. A heat index or a model run is not an alert.",
                "why": "A 'which is not' question is common.",
            },
        ],
    },
    # ------------------------------------------------------------------ 24
    {
        "unit": 6,
        "name": "Meteorology: Protective Actions & Safety Myths",
        "description": "What to do for each hazard, what to do in a vehicle, how deep floodwater is dangerous, and the myths that get people hurt.",
        "goals": [
            "State the right protective action for tornado, hurricane, flood, lightning, winter storm and heat.",
            "Choose whether to stay in or leave a vehicle for each hazard.",
            "Reject the common safety myths with the correct reason.",
        ],
        "sections": [
            {
                "heading": "The right action for each hazard",
                "body": (
                    "Preparedness means knowing your risks, having a plan and a shelter, and a kit with water, food, "
                    "medicine, light, batteries and a radio. Then act on the hazard:\n\n"
                    "TORNADO: go to the lowest floor, an interior room without windows, and cover your head. Leave mobile "
                    "homes and vehicles for a sturdy building. HURRICANE: evacuate when told; run from water and hide from "
                    "wind. Surge is the reason for coastal evacuation. FLASH FLOOD: move to higher ground; Turn Around, Don't "
                    "Drown. About 6 inches of moving water can knock an adult down, about 12 inches can float most cars and "
                    "about 2 feet can carry away SUVs and trucks. LIGHTNING: when thunder roars, go indoors, and wait 30 "
                    "minutes after the last thunder. WINTER STORM: stay off the roads and stay warm. HEAT: drink water, use "
                    "air conditioning and never leave a person or pet in a parked car.\n\n"
                    "After a hurricane, stay out until officials say it is safe, avoid floodwater and downed lines, and run "
                    "generators outdoors, far from windows, to avoid carbon monoxide."
                ),
                "infographic": "safe_actions",
            },
            {
                "heading": "Stranded in a vehicle, and the myths",
                "body": (
                    "BLIZZARD: stay with the car; it is shelter and easy to spot. Run the engine about 10 minutes an hour with "
                    "the exhaust pipe clear and a window cracked. LIGHTNING: a hard-topped metal vehicle is safe because the "
                    "metal shell carries current around you; the tires do nothing. Convertibles and motorcycles are not "
                    "safe. TORNADO: get to a sturdy building if you can reach one. If not, either stay buckled in the car "
                    "with your head below the windows and covered, or lie in a ditch noticeably lower than the road. Never "
                    "shelter under an overpass. FLOOD: never drive into water; if the car stalls and water rises, get out. "
                    "HURRICANE: do not be on the road when it arrives. HEAT: a parked car rises about 20 F in 10 minutes.\n\n"
                    "MYTHS: opening windows does not equalize pressure and wastes time. Overpasses funnel wind and debris. "
                    "A tornado watch does not mean one was seen. Tornadoes do hit cities, valleys and rivers. Rubber tires do "
                    "not protect you; metal on your body does not attract lightning; lightning does strike twice and can "
                    "strike over 10 miles from the rain; lying flat is not safe. The calm eye does not mean it is over; the "
                    "back eyewall follows. A Category 1 still floods. Wind cannot cool pipes below the air temperature."
                ),
            },
        ],
        "word_bank": [
            ("Safe room", "An interior room or basement area with sturdy cover and no windows."),
            ("Evacuation zone", "A coastal area told to leave because of surge risk."),
            ("Turn Around, Don't Drown", "The rule against driving or walking into floodwater."),
            ("Faraday-cage effect", "A metal shell carrying current around its occupants to the ground."),
            ("Carbon monoxide", "A deadly odorless gas from engines, generators and heaters."),
            ("Bolt from the blue", "Lightning that strikes far from the storm's rain."),
            ("Hypothermia", "A dangerous fall in body temperature from cold exposure."),
        ],
        "key_facts": [
            "Tornado: lowest floor, interior, no windows, head covered. Never an overpass.",
            "Hurricane: run from water, hide from wind.",
            "Floodwater: 6 in knocks you down, 12 in floats cars, 24 in carries SUVs.",
            "Lightning: indoors, wait 30 minutes after the last thunder.",
            "Blizzard car: stay, engine about 10 min an hour, exhaust clear.",
            "A metal-topped car protects from lightning; the tires do not.",
            "Parked car heat: about 20 F in 10 minutes.",
        ],
        "quick_check": [
            ("Why is a car a safe place in lightning?", "Its metal shell carries current around you, not the tires."),
            ("What should you do if stranded in a blizzard?", "Stay with the car, run the engine briefly with the exhaust clear."),
            ("Is a highway overpass a safe tornado shelter?", "No: it funnels wind and debris."),
            ("How deep does moving water need to be to float most cars?", "About 12 inches."),
            ("Does the calm eye mean a hurricane is over?", "No: the back eyewall brings violent winds from the other side."),
        ],
        "cards": [
            {
                "term": "Tornado shelter",
                "badge": ("SHELTER", "low and inside", RED),
                "analogy": "Put walls between you and the sky.",
                "explanation": "Lowest floor, interior room, no windows, head covered. Leave mobile homes and cars; never use an overpass.",
                "why": "The most common scenario question.",
            },
            {
                "term": "Run from water",
                "badge": ("EVACUATE", "for surge", BLUE),
                "analogy": "Wind you can hide from; water you cannot.",
                "explanation": "Coastal evacuations are driven by storm surge. Leave early, before roads flood.",
                "why": "Explains why a Cat 1 can still kill.",
            },
            {
                "term": "Flood depths",
                "badge": ("6-12-24", "inches", COLD),
                "analogy": "A little water moves a lot.",
                "explanation": "6 in knocks down an adult, 12 in floats most cars, 24 in carries SUVs and trucks.",
                "why": "Numbers are testable.",
            },
            {
                "term": "Lightning rule",
                "badge": ("30 MIN", "after last thunder", GOLD),
                "analogy": "Wait for the all clear, not the first blue sky.",
                "explanation": "Go indoors at the first thunder and wait 30 minutes after the last. A hard-topped car or a building is safe.",
                "why": "Both the rule and the reason are asked.",
            },
            {
                "term": "Stranded in a blizzard",
                "badge": ("STAY", "with the car", ICE),
                "analogy": "A shell is easier to find than a person.",
                "explanation": "Run the engine about 10 minutes an hour with the exhaust clear, crack a window and make the car visible.",
                "why": "Carbon monoxide is the hidden danger.",
            },
            {
                "term": "Safety myths",
                "badge": ("MYTH", "windows, overpass", PURPLE),
                "analogy": "Advice that sounds smart and fails.",
                "explanation": "Opening windows and overpasses do not help; tires do not stop lightning; the eye is not the end.",
                "why": "True-false items live here.",
            },
        ],
    },
    # ------------------------------------------------------------------ 25
    {
        "unit": 6,
        "name": "Meteorology: Historic Hurricanes",
        "description": "The ten hurricanes on the closed case-study list, what each teaches, and a few famous extras.",
        "goals": [
            "Place each closed-list hurricane by year, landfall and strength.",
            "Say what meteorological lesson each one teaches.",
            "Read hurricane data in the right units.",
        ],
        "sections": [
            {
                "heading": "The closed list, 1900 to 2025",
                "body": (
                    "The rules list the hurricane cases and promise to give you the data, so aim to recognize and explain. "
                    "Wind is 1-minute sustained and pressure is minimum central; death tolls vary by source.\n\n"
                    "GALVESTON (1900): Category 4, about 8,000 dead, the deadliest U.S. natural disaster. A 15 ft surge "
                    "washed over an island under 9 ft high, with almost no warning. The city built a seawall and raised the "
                    "ground. ANDREW (1992): a small Category 5 at Homestead, Florida (165 mph, 922 hPa), huge wind damage in "
                    "a narrow path; it led to stronger building codes. KATRINA (2005): Category 3 at landfall in Louisiana "
                    "after a Category 5 peak. Its huge wind field made a record 28 ft surge in Mississippi, and levee "
                    "failures flooded most of New Orleans.\n\n"
                    "SANDY (2012): post-tropical at landfall in New Jersey, enormous, turned west by a blocking high and a "
                    "deep trough; record storm tide in New York. IDA (2021): Category 4 in Louisiana, and its remnants "
                    "dropped 3.15 inches in an hour on Central Park, with the first flash flood emergency in New York City. "
                    "IAN (2022): Category 4 in southwest Florida with a 10 to 15 ft surge and slow, record inland flooding."
                ),
                "infographic": "hist_hurricanes",
            },
            {
                "heading": "Recent storms and extras",
                "body": (
                    "HILARY (2023): a tropical storm when it reached Baja California, with the first tropical watches ever for "
                    "southern California and a record wet day in Death Valley. HELENE (2024): a Category 4 in Florida's Big "
                    "Bend; a wet predecessor event plus mountain lift gave catastrophic flooding in western North Carolina, "
                    "far inland. ERIN (2025): rapid intensification to Category 5 at sea, concentric eyewalls, and a large "
                    "size that brought surf and rip currents to the East Coast without landfall. MELISSA (2025): about 185 "
                    "mph at landfall in southwest Jamaica, tying the strongest Atlantic landfall on record, and slow "
                    "enough to bring extreme rain.\n\n"
                    "OFTEN TESTED, NOT ON THE LIST: Patricia (2015, 872 hPa, strongest measured in the Western Hemisphere), "
                    "Harvey (2017, 60.58 inches of rain from stalling), Irma, Maria, Michael (Category 5 at Mexico "
                    "Beach), Florence (Category 1 but 36 inches of rain) and Dorian (a Category 5 that stalled over the "
                    "Bahamas).\n\n"
                    "DATA TIPS: knots times 1.15 is mph; 29.92 inHg is 1013 hPa; landfall times may be UTC. Tie the data "
                    "to a process: rapid intensification, stalling, recurvature or blocking."
                ),
            },
        ],
        "word_bank": [
            ("Rapid intensification", "A wind increase of at least 30 kt in 24 hours."),
            ("Storm tide", "Surge plus the astronomical tide."),
            ("Post-tropical", "No longer a tropical cyclone, but still a dangerous storm."),
            ("Predecessor rain event", "Heavy rain before a storm arrives that primes the ground."),
            ("Blocking high", "A stalled high that steers storms in unusual directions."),
            ("Landfall", "The center of the storm crossing the coastline."),
        ],
        "key_facts": [
            "Galveston 1900: Cat 4, about 8,000 dead, 15 ft surge, seawall afterward.",
            "Andrew 1992: small Cat 5, 165 mph, led to building codes.",
            "Katrina 2005: Cat 3 landfall, 28 ft surge record, levee failures.",
            "Sandy 2012: post-tropical, huge, blocked into New Jersey.",
            "Ida 2021: Cat 4; remnants flooded New York City.",
            "Ian 2022: Cat 4; 10-15 ft surge. Helene 2024: inland mountain flooding.",
            "Erin 2025: Cat 5, no landfall. Melissa 2025: about 185 mph in Jamaica.",
        ],
        "quick_check": [
            ("Why was Galveston so deadly?", "A 15 ft surge over a low island with almost no warning."),
            ("Why was Sandy unusual?", "It was huge and was turned west into New Jersey by a blocking high and a trough."),
            ("What made Katrina's surge so large for a Category 3?", "A very large wind field, after a Category 5 peak."),
            ("What caused Helene's inland disaster?", "A wet predecessor event and mountain lift on top of the storm's rain."),
            ("How do you convert knots to mph?", "Multiply by about 1.15."),
        ],
        "cards": [
            {
                "term": "Galveston 1900",
                "badge": ("1900", "deadliest", RED),
                "analogy": "A wave over a sandbar with no alarm.",
                "explanation": "Category 4, about 8,000 dead, a 15 ft surge. Led to a seawall and raising the island.",
                "why": "The oldest case on the list.",
            },
            {
                "term": "Andrew 1992",
                "badge": ("ANDREW", "small Cat 5", WARM),
                "analogy": "A narrow, powerful drill.",
                "explanation": "165 mph at Homestead, extreme damage in a narrow swath, and stronger Florida building codes afterward.",
                "why": "Shows that size and intensity differ.",
            },
            {
                "term": "Katrina 2005",
                "badge": ("KATRINA", "28 ft surge", BLUE),
                "analogy": "A big wind field makes a big wave.",
                "explanation": "Category 3 at landfall but a record surge and levee failures in New Orleans.",
                "why": "Category is not the whole story.",
            },
            {
                "term": "Sandy 2012",
                "badge": ("SANDY", "blocked left", PURPLE),
                "analogy": "A wall that turns the car into the driveway.",
                "explanation": "A blocking high and a trough sent it into New Jersey; huge size and record surge in New York.",
                "why": "Blocking and extratropical transition.",
            },
            {
                "term": "Ida 2021",
                "badge": ("IDA", "NYC flood", COLD),
                "analogy": "A hurricane's leftovers still bring the storm.",
                "explanation": "Category 4 in Louisiana, then 3.15 in in one hour on Central Park and a first NYC flash flood emergency.",
                "why": "Remnants can be the deadliest part.",
            },
            {
                "term": "Helene 2024",
                "badge": ("HELENE", "inland flood", GREEN),
                "analogy": "A sponge squeezed twice by mountains.",
                "explanation": "Prior rain plus upslope lift gave catastrophic flooding in the southern Appalachians, far from the coast.",
                "why": "Inland flooding from terrain.",
            },
        ],
    },
    # ------------------------------------------------------------------ 26
    {
        "unit": 6,
        "name": "Meteorology: Historic Winter, Flood, Drought & Tornado Events",
        "description": "The Blizzard of 1888, Dust Bowl, 1974 Super Outbreak, 2011 outbreaks, Great Flood of 1993 and Storm of the Century.",
        "goals": [
            "Give the cause, scale and consequence of each non-hurricane case.",
            "Link each event to the weather pattern behind it.",
        ],
        "sections": [
            {
                "heading": "Six events and the patterns behind them",
                "body": (
                    "BLIZZARD OF 1888 (March 11-14): a nor'easter that deepened off the mid-Atlantic coast and pulled Arctic "
                    "air into Atlantic moisture. Rain turned to heavy snow: 40 to 50 inches in parts of Connecticut, "
                    "Massachusetts and New York, drifts of 40 to 50 feet, over 400 deaths. New York then moved its wires "
                    "underground and built its subway.\n\n"
                    "DUST BOWL (1930s): drought and record heat plus the plowing of native grass left bare soil that strong "
                    "winds lifted into black blizzards, worst on Black Sunday, April 14, 1935. The answers were the Soil "
                    "Conservation Service, contour plowing, cover crops and shelterbelts planted across the Plains.\n\n"
                    "1974 SUPER OUTBREAK (April 3-4): 148 tornadoes in 13 states, 30 rated F4 or F5, including the Xenia, "
                    "Ohio F5. A deep Midwest low, a strong jet and strong low-level shear over warm moist air. It led to a "
                    "wider NOAA Weather Radio network and Fujita's damage surveys.\n\n"
                    "APRIL 2011: April 25-28 produced about 360 tornadoes in 21 states, 324 tornado deaths and four EF5 "
                    "tornadoes on April 27, mostly in Alabama and Mississippi; April set a record month of about 750 "
                    "tornadoes. Dixie Alley storms are fast, rain-wrapped and often at night.\n\n"
                    "GREAT FLOOD OF 1993 (summer): soaked soils, then a blocking pattern (ridge in the East, trough in the "
                    "West) held a front over the Midwest while nightly MCSs fed by the low-level jet trained over the same "
                    "basins. Over 1,000 levees failed.\n\n"
                    "STORM OF THE CENTURY (March 12-14, 1993): a Gulf low that bombed under a deep upper trough, with about "
                    "960 hPa, blizzard conditions from Alabama to New England, surge in Florida and tornadoes there. It was "
                    "one of the first major storms forecast days ahead by computer models."
                ),
                "infographic": "hist_events",
            },
        ],
        "word_bank": [
            ("Nor'easter", "A coastal low that brings northeast wind, heavy snow or rain to the East Coast."),
            ("Black blizzard", "A dust storm of the Dust Bowl, lifting bare topsoil."),
            ("Super Outbreak", "A record-scale tornado outbreak over several states."),
            ("Dixie Alley", "The Southeast tornado region, with fast, rain-wrapped, nighttime tornadoes."),
            ("Training", "Storms moving repeatedly over the same area."),
            ("Shelterbelt", "A line of trees planted to slow wind over farmland."),
            ("Bomb cyclone", "A low whose pressure falls about 24 hPa or more in 24 hours (at 60 N; scaled by latitude elsewhere)."),
        ],
        "key_facts": [
            "1888: nor'easter, 40-50 in of snow, 400+ deaths; wires went underground.",
            "Dust Bowl: drought plus plowing; Black Sunday April 14, 1935; shelterbelts from 1935.",
            "1974: 148 tornadoes, April 3-4, Xenia F5, 13 states.",
            "April 25-28, 2011: about 360 tornadoes, 324 deaths, four EF5s on the 27th.",
            "1993 flood: blocking pattern, training MCSs, over 1,000 levees failed.",
            "1993 Storm of the Century: about 960 hPa, forecast days ahead.",
        ],
        "quick_check": [
            ("Why did the Dust Bowl blow so much soil?", "Drought and heat, plus plowed, bare fields and strong winds."),
            ("What pattern caused the Great Flood of 1993?", "A blocking ridge and trough held a front in place while MCSs trained over the same basins."),
            ("What came out of the 1974 Super Outbreak?", "A wider NOAA Weather Radio network and Fujita's damage-survey work."),
            ("When was the worst 2011 outbreak day?", "April 27."),
            ("What was special about the 1993 Storm of the Century forecast?", "It was predicted days ahead by computer models."),
        ],
        "cards": [
            {
                "term": "Blizzard of 1888",
                "badge": ("1888", "nor'easter", ICE),
                "analogy": "The storm that sent New York's wires underground.",
                "explanation": "A rapidly deepening coastal low pulled Arctic air into Atlantic moisture: 40-50 in of snow, huge drifts, 400+ dead.",
                "why": "The standard nor'easter case.",
            },
            {
                "term": "Dust Bowl",
                "badge": ("DUST", "drought + plow", WARM),
                "analogy": "Dry land with no grass to hold it.",
                "explanation": "Drought and heat plus deep plowing left bare soil. Black Sunday was April 14, 1935. Fixes: SCS, contour plowing, shelterbelts.",
                "why": "A human-and-weather cause question.",
            },
            {
                "term": "1974 Super Outbreak",
                "badge": ("1974", "148 tornadoes", RED),
                "analogy": "A whole season's tornadoes in two days.",
                "explanation": "April 3-4, 13 states, Xenia F5. Deep low, strong jet and shear over warm moist air.",
                "why": "Ties shear and the jet to outbreaks.",
            },
            {
                "term": "April 2011 outbreaks",
                "badge": ("2011", "324 deaths", GOLD),
                "analogy": "Dixie Alley at its worst.",
                "explanation": "April 25-28: about 360 tornadoes, four EF5s on the 27th. April 2011 set the record for tornadoes in a month.",
                "why": "Large outbreak data questions.",
            },
            {
                "term": "Great Flood of 1993",
                "badge": ("1993", "training MCS", BLUE),
                "analogy": "A conveyor belt of storms over one basin.",
                "explanation": "Wet soils plus a blocking pattern and a stalled front let MCSs train for weeks. Over 1,000 levees failed.",
                "why": "Blocking and training are key words.",
            },
            {
                "term": "Storm of the Century",
                "badge": ("1993", "bomb", PURPLE),
                "analogy": "A winter hurricane from Cuba to Canada.",
                "explanation": "March 12-14: about 960 hPa, blizzard conditions from Alabama to New England, surge and tornadoes in Florida.",
                "why": "The top of the NESIS ranking.",
            },
        ],
    },
    # ------------------------------------------------------------------ 27
    {
        "unit": 6,
        "name": "Meteorology: Pitfalls & How Tournaments Test This",
        "description": "Eight common traps, the shape of tournament questions, and how to answer them.",
        "goals": [
            "Avoid the eight classic pitfalls.",
            "Know the question formats and what scores points.",
            "Use a simple routine on data-display questions.",
        ],
        "sections": [
            {
                "heading": "Eight traps that cost points",
                "body": (
                    "1. A WATCH is not a WARNING: favorable conditions versus happening now. 2. SAFFIR-SIMPSON IS WIND ONLY: "
                    "category says nothing about surge, rain or size, so a weak slow storm can be deadlier. 3. VELOCITY shows "
                    "motion toward or away from the radar only; cross-beam wind reads near zero, rotation is an inbound "
                    "next to outbound couplet, and a TVS is not proof of a tornado on the ground (a debris signature on "
                    "correlation coefficient is stronger). 4. SHEAR helps supercells and squall lines but tilts and weakens "
                    "hurricanes.\n\n"
                    "5. SEVERE means 1 inch hail, 58 mph wind or a tornado; lightning and rain do not count. 6. SLEET vs "
                    "FREEZING RAIN: both need a warm layer aloft; a deep cold surface layer refreezes drops into sleet, a "
                    "thin one leaves supercooled drops that freeze on contact. 7. A 100-YEAR FLOOD is a 1 percent chance "
                    "each year, about 26 percent over 30 years. 8. OPENING WINDOWS does not save a house; get to shelter."
                ),
                "infographic": "pitfalls_exam",
            },
            {
                "heading": "How tournaments ask",
                "body": (
                    "The archive of 1,965 Division B questions from four seasons is about half free response (978), 37 "
                    "percent multiple choice, 8 percent true-false, 4 percent select all and 1 percent numeric. 'Explain why' "
                    "is the most common task, so reasoning earns the most points. At least half of a 2027 test rests on "
                    "data displays: images, maps, graphs and soundings.\n\n"
                    "Frequent topics: hurricane, thunderstorm and tornado words appear in hundreds of prompts. In the "
                    "wider bank, about 11 percent of in-scope questions are humidity, lapse rates and stability; 10 percent "
                    "pressure, Coriolis and circulation; 7 percent thunderstorms; 6.5 percent fronts; 6 percent tropical "
                    "cyclones; 6 percent air masses. The basics from Unit 1 therefore carry about half the points. Common "
                    "correct answers include cumulonimbus, cold front, infrared, hail and freezing rain.\n\n"
                    "Typical tasks: identify a radar feature from an image, compute the distance to lightning, rank storms "
                    "on a scale from damage descriptions, explain why a hurricane weakened, choose a protective action, or "
                    "read a sounding for stability. For any data question: name the product, read the units, name the "
                    "process, and connect it to the hazard."
                ),
            },
        ],
        "word_bank": [
            ("Couplet", "Inbound velocities next to outbound ones: a sign of rotation."),
            ("TVS", "Tornado vortex signature: strong rotation on radar, not proof of a tornado."),
            ("Correlation coefficient", "A radar product that shows mixed shapes such as debris."),
            ("Supercooled", "Liquid water below 0 C."),
            ("Return period", "The average gap between floods of a given size (100 years means 1 percent a year)."),
            ("Free response", "An open question that is graded on reasoning."),
        ],
        "key_facts": [
            "Watch is favorable; warning is happening.",
            "Saffir-Simpson is wind only.",
            "Velocity sees only toward or away; rotation is a couplet.",
            "Shear helps storms and hurts hurricanes.",
            "Severe: 1 in hail, 58 mph, tornado.",
            "A 100-year flood is 1 percent a year, about 26 percent in 30 years.",
            "Archive: about 50 percent free response, 37 percent multiple choice.",
            "Routine: product, units, process, hazard.",
        ],
        "quick_check": [
            ("What does a 100-year flood mean?", "A 1 percent chance each year."),
            ("Why is a TVS not proof of a tornado?", "It shows strong rotation aloft; only ground-level evidence such as a debris signature confirms it."),
            ("What decides sleet versus freezing rain?", "How deep the cold layer at the surface is."),
            ("What does a velocity image actually show?", "Motion toward or away from the radar only."),
            ("What is the four-step routine for a data question?", "Name the product, read the units, name the process, connect it to the hazard."),
        ],
        "cards": [
            {
                "term": "Watch vs warning trap",
                "badge": ("TRAP 1", "watch / warn", GOLD),
                "analogy": "A weather forecast versus the rain on your head.",
                "explanation": "Watch: conditions favorable. Warning: happening or imminent. Don't swap them.",
                "why": "The most common wrong answer.",
            },
            {
                "term": "Category is wind only",
                "badge": ("TRAP 2", "wind only", BLUE),
                "analogy": "A speedometer that ignores the road.",
                "explanation": "Saffir-Simpson ignores surge, rain and size. Slow, weak storms can kill the most.",
                "why": "Explains Katrina, Florence and Harvey.",
            },
            {
                "term": "Velocity is one-dimensional",
                "badge": ("TRAP 3", "toward / away", RED),
                "analogy": "A radar that only sees the speed you drive straight at it.",
                "explanation": "Cross-beam wind reads near zero. Rotation is a couplet. A TVS alone does not prove a tornado.",
                "why": "A frequent radar question.",
            },
            {
                "term": "Shear cuts both ways",
                "badge": ("TRAP 4", "help / harm", PURPLE),
                "analogy": "Good for a spinning top, bad for a tower of blocks.",
                "explanation": "Strong shear organizes supercells and squall lines but tilts and weakens a tropical cyclone.",
                "why": "A classic compare question.",
            },
            {
                "term": "Return period",
                "badge": ("100-YR", "1% / yr", COLD),
                "analogy": "Rolling a hundred-sided die every year.",
                "explanation": "A 100-year flood has a 1 percent chance each year and about 26 percent over 30 years.",
                "why": "Probability misconceptions.",
            },
            {
                "term": "Question routine",
                "badge": ("ROUTINE", "4 steps", GREEN),
                "analogy": "A checklist before the takeoff.",
                "explanation": "Name the product, read the units and time zone, name the process, connect it to the hazard.",
                "why": "Works on every data display.",
            },
        ],
    },
]
