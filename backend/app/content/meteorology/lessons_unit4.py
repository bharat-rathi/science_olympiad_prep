"""Unit 4 -- Thunderstorm Hazards: storm types and supercells, lightning
and thunder, precipitation / hail / floods, damaging winds, and tornadoes and
waterspouts. Same lesson-chapter format as lessons_unit1.py. Written in our
own words from NOAA / NWS-style facts.
"""

from app.content.meteorology.svg import BLUE, COLD, GOLD, GREEN, ICE, PURPLE, RED, WARM

UNIT4 = [
    # ------------------------------------------------------------------ 12
    {
        "unit": 4,
        "name": "Meteorology: Thunderstorm Types & Supercells",
        "description": "What makes a storm severe, the life cycle of an ordinary thunderstorm, multicells, squall lines and MCSs, and the structure of a supercell.",
        "goals": [
            "State the NWS definition of a severe thunderstorm.",
            "Describe the three stages of an air-mass thunderstorm.",
            "Compare single cells, multicells, squall lines, MCSs and supercells.",
            "Label the parts of a supercell and name LP, classic and HP types.",
        ],
        "sections": [
            {
                "heading": "Ingredients and the life cycle",
                "body": (
                    "A THUNDERSTORM is any storm that makes thunder, so it always has lightning. The NWS calls it SEVERE when it "
                    "produces hail 1 inch or larger, wind gusts of 58 mph (50 kt) or more, or a tornado. Heavy rain, flash "
                    "floods and frequent lightning are dangerous but do not by themselves make a storm severe.\n\n"
                    "Ingredients: MOISTURE in the lowest 1-2 km (it forms the cloud and releases latent heat), INSTABILITY "
                    "(high CAPE), and LIFT (surface heating, a front, dryline, outflow boundary, sea breeze or mountains). "
                    "For organized, long-lived severe storms add VERTICAL WIND SHEAR: it tilts the updraft so rain falls "
                    "beside it instead of through it. Storms move with the average wind of the cloud layer (roughly 700-500 "
                    "hPa), so arrival time is just distance divided by speed.\n\n"
                    "An ordinary AIR-MASS (single-cell) storm forms in warm, humid air with weak shear and lives 30-60 "
                    "minutes:\n"
                    "• CUMULUS stage (10-15 min): updrafts only; cumulus grows into towering cumulus; entrainment begins.\n"
                    "• MATURE stage (15-30 min): updrafts and downdrafts side by side; begins when precipitation reaches the "
                    "ground; the heaviest rain, hail, lightning and strongest gusts; the anvil spreads; the gust front races out.\n"
                    "• DISSIPATING stage (10-20 min): downdrafts dominate; cold outflow cuts off the warm inflow; light rain.\n\n"
                    "With weak shear the rain falls back through the updraft, and precipitation loading plus evaporative cooling "
                    "make a downdraft that kills the storm. Afterwards the air is more STABLE: the storm overturned the "
                    "unstable layer, so new storms rarely form in the cold pool, but its outflow edge can lift unstable air "
                    "nearby. ENTRAINMENT is the mixing of drier air into the cloud; it dilutes the updraft but feeds the "
                    "downdraft.\n\n"
                    "Worked example: a squall line moves east at 57 km/h and is 17 km away; 17 / 57 = 0.298 h = 17.9 minutes."
                ),
                "infographic": "storm_life_cycle",
            },
            {
                "heading": "Multicells, squall lines and MCSs",
                "body": (
                    "• MULTICELL CLUSTER: cells at different stages; each cell's outflow triggers the next, usually on the "
                    "upwind (south or southwest) flank. Moderate hail, flash floods, gusts. Back-building (new cells on the "
                    "upwind side) and TRAINING (cells passing one after another over the same spot) cause flash floods.\n"
                    "• SQUALL LINE: a line of storms 100-1,000 km long with a shelf cloud on the gust front, a trailing "
                    "STRATIFORM rain region behind, and a REAR-INFLOW JET that can bow the line into a bow echo. Main threat is "
                    "straight-line wind; tornadoes are brief and weak.\n"
                    "• MCS (mesoscale convective system): any organized cluster or line of storms at least about 100 km across "
                    "with a shared rain shield. Lasts 3-12+ hours.\n"
                    "• MCC (mesoscale convective complex): a large, round MCS defined from satellite: cold cloud shield of "
                    "at least 100,000 km2 colder than -32 C, inner core of 50,000 km2 colder than -52 C, lasting at least 6 "
                    "hours. It grows overnight on the Plains, fed by the low-level jet, and brings flooding more than "
                    "tornadoes.\n"
                    "• DERECHO: a wind-damage outcome of a fast-moving MCS, not a storm shape (see Damaging Winds).\n\n"
                    "Where two outflow boundaries collide, or one meets a front, dryline or sea breeze, the lifting is much "
                    "stronger and new storms often erupt at the intersection. Scattered storms' cold pools merge into one big "
                    "pool, and the cells organize into an MCS, typically in the evening (UPSCALE GROWTH).\n\n"
                    "Climatology: about 16 million thunderstorms a year worldwide; about 100,000 in the U.S., roughly 10 "
                    "percent severe. Florida (Tampa-Orlando, 'Lightning Alley') has the most thunder days. Large hail peaks on "
                    "the High Plains, tornadoes in the Plains and Southeast. Ordinary storms peak 3 to 7 p.m. local time; Plains "
                    "MCSs peak overnight."
                ),
            },
            {
                "heading": "Supercells",
                "body": (
                    "A SUPERCELL has a deep, persistent, rotating updraft, the MESOCYCLONE, 2-10 km across. Supercells are the "
                    "least common type but make most large hail and nearly all strong and violent tornadoes. Updrafts are "
                    "commonly 25-40 m/s (55-90 mph) and can top 50 m/s.\n\n"
                    "WHY IT ROTATES: shear creates horizontal spin near the ground (like a pencil rolling between two hands). "
                    "The updraft tilts that spin upright and stretches it. When the low-level winds veer (turn clockwise) with "
                    "height, the inflow spins along its direction of motion (streamwise vorticity). Shear also tilts the "
                    "updraft so rain falls downshear, away from the inflow.\n\n"
                    "PARTS: main updraft and rain-free base (south or southwest side, inflow from the southeast); "
                    "mesocyclone; WALL CLOUD below it; FORWARD-FLANK DOWNDRAFT (FFD), the main rain and hail core ahead of the "
                    "updraft; REAR-FLANK DOWNDRAFT (RFD), drier air that wraps around the mesocyclone, makes the clear slot "
                    "and tightens rotation; gust fronts from both downdrafts (where they meet near the updraft, tornadoes "
                    "usually form); FLANKING LINE; BWER (a radar vault of weak echo in the updraft); anvil and overshooting top.\n\n"
                    "TYPES by how much rain falls near the updraft:\n"
                    "• LP (low precipitation): little rain, sculpted striated updraft, weak or no hook; large hail; dry High Plains.\n"
                    "• CLASSIC: rain-free base, wall cloud, clear slot, hook echo; large hail and the most long-lived tornadoes.\n"
                    "• HP (high precipitation): rain wraps around the updraft; rain-wrapped tornadoes that are hard to see, "
                    "flash flooding; moister East.\n\n"
                    "In a clockwise-curved hodograph a storm may split; the RIGHT-MOVER (cyclonic) is favored and produces most "
                    "tornadoes; the left-mover rotates anticyclonically. Only a minority of mesocyclones make a tornado. "
                    "Supercells are defined by rotation, not size or tornadoes, and hail and wind are much more common than "
                    "tornadoes."
                ),
                "infographic": "supercell_plan",
            },
        ],
        "word_bank": [
            ("Severe thunderstorm", "Hail 1 inch or larger, gusts 58 mph or more, or a tornado."),
            ("Entrainment", "Mixing of drier outside air into a cloud."),
            ("Precipitation loading", "Falling rain and hail dragging air down."),
            ("Multicell", "A cluster or line of storms at different stages."),
            ("Training / back-building", "Cells repeatedly crossing, or forming upwind of, the same spot."),
            ("Squall line", "A long line of thunderstorms with a gust front and trailing stratiform rain."),
            ("MCS / MCC", "A mesoscale convective system; a large round MCS defined from satellite."),
            ("Supercell", "A thunderstorm with a persistent rotating updraft."),
            ("Mesocyclone", "The 2-10 km wide rotating updraft of a supercell."),
            ("FFD / RFD", "Forward-flank downdraft (rain and hail core); rear-flank downdraft (dry, wraps around)."),
            ("LP / classic / HP", "Low-, moderate- and high-precipitation supercells."),
            ("Right-mover", "The cyclonic, tornado-favoring half of a split storm."),
        ],
        "key_facts": [
            "Severe: hail 1 in or more, gusts 58 mph (50 kt) or more, or a tornado. Flooding and lightning alone do not make a storm severe.",
            "Ingredients: moisture, instability, lift; shear for organized storms. Weak shear: single cell; moderate: multicell, squall line; strong turning shear: supercell.",
            "Air-mass storm: cumulus (updrafts only) to mature (both, strongest) to dissipating (downdrafts only). 30-60 min.",
            "Squall line: gust front, shelf cloud, trailing stratiform rain, rear-inflow jet, bow echo. Training and back-building cause flash floods.",
            "MCC: at least 100,000 km2 below -32 C, core 50,000 km2 below -52 C, at least 6 h, round.",
            "Supercell: mesocyclone, FFD, RFD, hook echo, BWER, wall cloud. Types: LP, classic, HP. Right-mover makes tornadoes.",
        ],
        "quick_check": [
            ("A storm produces 0.75 inch hail and a lot of lightning. Is it severe?", "No; severe hail is 1 inch or larger."),
            ("In which stage does the first downdraft appear?", "The mature stage."),
            ("Why does a single-cell storm die quickly?", "With weak shear, its own rain falls through the updraft and the cold downdraft cuts off the warm inflow."),
            ("What does the RFD do in a supercell?", "It wraps around the mesocyclone, makes the clear slot and helps tighten rotation near the ground."),
            ("Which supercell type hides tornadoes in rain?", "The HP supercell."),
        ],
        "cards": [
            {
                "term": "Severe thunderstorm criteria",
                "badge": ("SEVERE", "1 in | 58 mph", RED),
                "analogy": "Three tripwires: any one makes the storm severe.",
                "explanation": "Hail 1 inch (quarter) or larger, wind gusts 58 mph (50 kt) or more, or a tornado.",
                "why": "A basic definition that appears everywhere.",
            },
            {
                "term": "Air-mass storm life cycle",
                "badge": ("3 STAGES", "up | both | down", COLD),
                "analogy": "Birth, adulthood, old age, ending when its own rain kills the updraft.",
                "explanation": "Cumulus: updrafts only. Mature: updraft and downdraft, strongest. Dissipating: downdrafts only, cold outflow cuts off inflow.",
                "why": "A very common stage-matching question.",
            },
            {
                "term": "Squall line",
                "badge": ("LINE", "gust front", WARM),
                "analogy": "A moving wall of storms pushing its own cold wind.",
                "explanation": "A line 100-1,000 km long with a gust front and shelf cloud, a trailing stratiform area and a rear-inflow jet. Main threat: straight-line wind.",
                "why": "Leads into bow echoes and derechos.",
            },
            {
                "term": "Mesocyclone",
                "badge": ("MESO", "2-10 km", PURPLE),
                "analogy": "A spinning top in the heart of the storm.",
                "explanation": "The deep rotating updraft of a supercell, from tilted and stretched shear spin. Not all mesocyclones make tornadoes.",
                "why": "The defining feature of a supercell.",
            },
            {
                "term": "FFD and RFD",
                "badge": ("FFD | RFD", "downdrafts", GREEN),
                "analogy": "A front door of heavy rain and a back door of dry air.",
                "explanation": "FFD: forward-flank downdraft with the rain and hail core. RFD: rear-flank downdraft; dry air that wraps around, makes the clear slot, tightens rotation.",
                "why": "Needed to read supercell diagrams.",
            },
            {
                "term": "LP, classic and HP supercells",
                "badge": ("LP | HP", "rain amount", BLUE),
                "analogy": "A dry sponge, a normal sponge and a soaked sponge.",
                "explanation": "LP: little rain, big hail. Classic: textbook structure. HP: rain wraps the updraft and hides tornadoes.",
                "why": "A standard classification question.",
            },
        ],
    },
    # ------------------------------------------------------------------ 13
    {
        "unit": 4,
        "name": "Meteorology: Lightning & Thunder",
        "description": "How clouds become electrified, the anatomy of a cloud-to-ground flash, types of lightning, detection, distance calculations, and lightning safety.",
        "goals": [
            "Explain the graupel-ice collision charging mechanism.",
            "Describe the stepped leader, return stroke and dart leader.",
            "Name the main types of lightning and transient luminous events.",
            "Estimate the distance to a strike from flash-to-bang time.",
        ],
        "sections": [
            {
                "heading": "How a cloud gets charged",
                "body": (
                    "Lightning is a giant electrical discharge that neutralizes charge built up in a thunderstorm. The "
                    "accepted explanation is the NON-INDUCTIVE (graupel-ice) COLLISION mechanism:\n\n"
                    "• In the MIXED-PHASE zone (0 to about -40 C), supercooled droplets, ice crystals and graupel coexist.\n"
                    "• When a crystal bounces off a graupel pellet, charge is exchanged. Below a reversal temperature of "
                    "about -10 to -15 C the graupel gains NEGATIVE charge and the crystal POSITIVE; at warmer temperatures the "
                    "signs reverse.\n"
                    "• The updraft carries the light positive crystals up to the top of the cloud and anvil; the heavy "
                    "negative graupel stays in the middle (about -10 to -25 C). A small positive pocket sits near the base.\n"
                    "• The ground under the storm becomes positively charged by induction and follows the storm.\n\n"
                    "Friction of air on drops, 'volatile electrons' and evaporation do not electrify clouds. A cloud needs ice "
                    "and strong updrafts, so it makes lightning only when it extends well above the freezing level (roughly "
                    "3 km or more into sub-freezing air, tops colder than -20 C, depth of at least about 6 km). Shallow "
                    "warm-rain showers rarely do. The older CONVECTION theory (updrafts carry ions) contributes little."
                ),
            },
            {
                "heading": "Anatomy of a cloud-to-ground flash",
                "body": (
                    "Air is a good insulator; it takes about 3 million volts per meter to break it down (less in a cloud, "
                    "helped by ice).\n\n"
                    "1. STEPPED LEADER: a faint, negatively charged channel steps down about 50 m at a time, branching, "
                    "searching for the path of least resistance. It is nearly invisible.\n"
                    "2. STREAMERS: within about 30-100 m of the ground, positive streamers rise from tall, pointed objects "
                    "(trees, poles, towers, people).\n"
                    "3. RETURN STROKE: when a streamer meets the leader, a current of about 30,000 amperes surges UP the "
                    "channel at roughly a third of the speed of light. This brilliant stroke is the flash you see. The "
                    "channel is only 1-3 cm wide but heats to about 50,000 F (about 28,000 C), five times the Sun's surface.\n"
                    "4. DART LEADERS and further strokes: if charge remains, a dart leader runs smoothly down the warm "
                    "channel and triggers another return stroke; a typical flash has 3 or 4 strokes about 40-50 milliseconds "
                    "apart (it flickers). A FLASH is the whole discharge; a STROKE is one return stroke.\n\n"
                    "THUNDER: the sudden heating raises pressure in the channel; air expands explosively and a shock wave "
                    "becomes the sound. A sharp crack means a close strike; rumbling is sound arriving from different parts "
                    "of a long channel at different times. Thunder is audible up to about 10 miles (15 km).\n\n"
                    "DISTANCE: light arrives instantly, so the delay is the travel time of sound. The speed of sound is about "
                    "331.3 + 0.606 T m/s (T in C), 343 m/s at 20 C. Rules of thumb: divide seconds by 3 for km, by 5 for "
                    "miles (exactly 2.9 s per km, 4.7 s per mile). Worked example: 24 s at 343 m/s = 8,232 m = 5.1 miles "
                    "(the rule gives 4.8). A wind blowing from the flash toward you adds to the speed of sound; a wind "
                    "toward the flash subtracts. If a height h and horizontal distance x are given, sound travels the straight "
                    "line sqrt(x2 + h2)."
                ),
                "infographic": "lightning_flash",
            },
            {
                "heading": "Types of lightning, detection and safety",
                "body": (
                    "• INTRACLOUD: inside one cloud; the most common type (about 75-80 percent of flashes). Cloud-to-cloud, "
                    "and cloud-to-air are also common.\n"
                    "• NEGATIVE CLOUD-TO-GROUND: about 90 percent of ground strikes. POSITIVE cloud-to-ground (from the "
                    "anvil or top): under 10 percent but higher peak current and longer continuing current, so it starts "
                    "more fires; common in the trailing stratiform region and winter storms.\n"
                    "• BOLT FROM THE BLUE: a strike that leaves the side of the storm and hits ground under clear sky up to "
                    "10 miles or more away.\n"
                    "• ANVIL CRAWLER: long, slow branching horizontal flashes under the anvil.\n"
                    "• SHEET lightning: in-cloud lightning lighting up the whole cloud. HEAT lightning: lightning from a storm "
                    "too far away (more than about 10-15 miles) to hear; unrelated to heat. DRY lightning: from high-based "
                    "storms with virga; starts wildfires.\n"
                    "• RIBBON and BEAD lightning: optical effects. BALL lightning: rare and poorly understood.\n"
                    "• ST. ELMO'S FIRE: a steady glow (corona discharge) on pointed objects; not lightning, but a strike may "
                    "be near.\n\n"
                    "TRANSIENT LUMINOUS EVENTS above storms: red SPRITES (50-90 km, from large positive strokes), ELVES "
                    "(expanding red rings near 90 km), BLUE JETS (cloud top to about 40-50 km) and GIGANTIC JETS (to about "
                    "90 km).\n\n"
                    "DETECTION: the National Lightning Detection Network senses radio pulses (direction finding plus "
                    "time-of-arrival). Lightning Mapping Arrays map flashes in 3-D from VHF radiation. The GOES "
                    "Geostationary Lightning Mapper sees optical flashes from space. A sudden 'lightning jump' often comes "
                    "10-20 minutes before severe weather.\n\n"
                    "SAFETY: 'When thunder roars, go indoors.' 30/30 rule: shelter when flash-to-bang is 30 s or less "
                    "(about 6 miles); stay until 30 minutes after the last thunder. Safe: an enclosed building or a "
                    "hard-topped metal vehicle (the metal shell, not the tires, protects you). A person who has been struck "
                    "carries no charge. The U.S. averages about 20 lightning deaths a year (over 300 in the 1940s); odds of "
                    "a strike (NWS, 2009-2018 data) are about 1 in 1.2 million a year, 1 in 15,300 in a lifetime. Humans start about 85 percent of "
                    "U.S. wildfires."
                ),
            },
        ],
        "word_bank": [
            ("Graupel", "Soft rimed ice pellets that carry negative charge in the mixed-phase zone."),
            ("Mixed-phase region", "The cloud zone (0 to about -40 C) where ice and supercooled water coexist."),
            ("Tripole", "The typical charge structure: positive top, negative middle, small positive base."),
            ("Stepped leader", "The faint negative channel that steps down from the cloud."),
            ("Return stroke", "The bright current surge up the channel; the flash you see."),
            ("Dart leader", "A fast, smooth leader that follows a return stroke down the same channel."),
            ("Flash vs stroke", "A flash is the whole discharge; a stroke is one return stroke."),
            ("Bolt from the blue", "A strike that travels far from the storm into clear sky."),
            ("Sprite / elf / jet", "Transient luminous events above thunderstorms."),
            ("NLDN / GLM", "Ground radio network and satellite optical lightning detectors."),
            ("30/30 rule", "Shelter at 30 s flash-to-bang; wait 30 minutes after the last thunder."),
            ("St. Elmo's fire", "A steady corona glow on pointed objects, not lightning."),
        ],
        "key_facts": [
            "Charging: graupel-ice collisions with supercooled water; crystals carry + up, graupel carries - down. Positive top, negative middle (-10 to -25 C), small + base.",
            "Flash: stepped leader (about 50 m steps), streamers, return stroke (30,000 A, 1/3 c), dart leaders. 3-4 strokes per flash, channel about 50,000 F.",
            "Distance: 3 s per km, 5 s per mile (exact 2.9 s and 4.7 s). Speed of sound 331.3 + 0.606 T m/s.",
            "75-80% of lightning is intracloud; about 90% of ground strikes are negative; positive strikes start more fires.",
            "Sprites 50-90 km; elves about 90 km; blue jets to 40-50 km. GLM sees lightning from space.",
            "Shelter at 30 s; stay 30 min after last thunder. About 20 U.S. deaths a year.",
        ],
        "quick_check": [
            ("What is the sign of charge on graupel in the main charging zone?", "Negative (below about -10 to -15 C)."),
            ("Which part of a cloud-to-ground flash is the brightest part you see?", "The return stroke, traveling from ground to cloud."),
            ("Thunder arrives 15 seconds after the flash. About how far is it?", "About 3 miles (15 / 5)."),
            ("Is heat lightning a different kind of lightning?", "No: it is ordinary lightning from a storm too far away to hear."),
            ("What does the 30/30 rule say?", "Go inside when flash-to-bang is 30 s or less; wait 30 minutes after the last thunder."),
        ],
        "cards": [
            {
                "term": "Graupel-ice collision charging",
                "badge": ("CHARGE", "graupel + ice", GOLD),
                "analogy": "Rubbing a balloon on hair, but with ice particles bouncing in an updraft.",
                "explanation": "Crystals and graupel collide among supercooled droplets. Below about -10 to -15 C the graupel gets negative charge and the crystal positive; the updraft sorts them.",
                "why": "The accepted mechanism and a standard test question.",
            },
            {
                "term": "Return stroke",
                "badge": ("RETURN", "ground to cloud", WARM),
                "analogy": "The bright reply to a quiet question.",
                "explanation": "When the stepped leader meets a streamer, about 30,000 A surges up the channel. The channel heats to about 50,000 F. This is the flash we see.",
                "why": "Often misdescribed as going downward.",
            },
            {
                "term": "Thunder and distance",
                "badge": ("3 s / km", "5 s / mile", PURPLE),
                "analogy": "Counting the gap between a firework's flash and its bang.",
                "explanation": "Sound takes about 2.9 s per km (4.7 s per mile). Divide seconds by 3 for km or by 5 for miles. Speed of sound is 331.3 + 0.606 T m/s.",
                "why": "A frequent calculation.",
            },
            {
                "term": "Positive lightning",
                "badge": ("+ CG", "from the anvil", RED),
                "analogy": "A rarer, heavier punch.",
                "explanation": "Under 10 percent of ground strikes come from the positive upper cloud or anvil but carry higher peak current and longer continuing current, so they start more fires.",
                "why": "Explains bolts from the blue.",
            },
            {
                "term": "Sprites, elves and jets",
                "badge": ("TLE", "above storms", ICE),
                "analogy": "Fireworks above the clouds.",
                "explanation": "Sprites: red, 50-90 km, from big positive strokes. Elves: expanding red rings near 90 km. Blue jets: blue cones up to 40-50 km.",
                "why": "Matching question on transient luminous events.",
            },
            {
                "term": "30/30 rule",
                "badge": ("30 | 30", "safety", GREEN),
                "analogy": "A two-step stoplight for lightning.",
                "explanation": "If the flash-to-bang is 30 seconds or less (about 6 miles), go to shelter; wait 30 minutes after the last thunder before going out.",
                "why": "Lightning is the first hazard to arrive and the last to leave.",
            },
        ],
    },
    # ------------------------------------------------------------------ 14
    {
        "unit": 4,
        "name": "Meteorology: Hail, Precipitation Types & Floods",
        "description": "How precipitation forms, rain, snow, sleet, freezing rain and hail, what the temperature profile decides, hail growth and size, and the kinds of floods and their causes.",
        "goals": [
            "Compare collision-coalescence and the Bergeron process.",
            "Tell snow, sleet, freezing rain, graupel and hail apart.",
            "Explain how hailstones grow and how size relates to the updraft.",
            "Separate flash, urban, river and coastal floods and describe runoff.",
        ],
        "sections": [
            {
                "heading": "How precipitation forms",
                "body": (
                    "A cloud droplet is about 0.01-0.02 mm across and falls about 1 cm/s; a raindrop is about 2 mm, a million "
                    "times the volume, and falls 6-7 m/s. Condensation alone is too slow, so two processes bridge the gap:\n\n"
                    "• COLLISION-COALESCENCE (warm clouds, tropics): big drops fall faster, overtake small ones and merge. "
                    "Deeper clouds and stronger updrafts mean more collisions.\n"
                    "• BERGERON (ICE-CRYSTAL) PROCESS (cold clouds, mid-latitudes, the upper parts of thunderstorms): between 0 "
                    "and -40 C ice crystals and supercooled droplets coexist. Saturation vapor pressure is lower over ice "
                    "than over water, so air saturated for droplets is supersaturated for ice; vapor leaves the droplets and "
                    "deposits on the crystals. It works best around -10 to -20 C.\n\n"
                    "Water supercools because freezing needs an ICE NUCLEUS (certain dusts, bacteria, silver iodide); ice "
                    "nuclei are far scarcer than condensation nuclei. Pure tiny droplets freeze on their own only near "
                    "-40 C. RIMING: supercooled droplets freezing onto falling ice (graupel, then hail). AGGREGATION: crystals "
                    "sticking into big flakes, most effective near 0 C. Snow crystals grow as plates near -2 C, needles "
                    "and columns near -5 C, and dendrites near -12 to -18 C (the dendritic growth zone, fluffy snow). Melting "
                    "and evaporation absorb heat, so they cool the air; evaporation below cloud base drives downbursts. Big "
                    "raindrops are flattened 'hamburger buns', not teardrops, and break up above 5-6 mm."
                ),
            },
            {
                "heading": "Precipitation types",
                "body": (
                    "• DRIZZLE: drops under 0.5 mm. RAIN: 0.5 mm or more. FREEZING RAIN or drizzle: liquid that freezes on "
                    "contact (glaze).\n"
                    "• SNOW: ice crystals and aggregates. SNOW GRAINS: tiny flat grains from stratus.\n"
                    "• GRAUPEL (snow pellets, 'soft hail'): soft, white, opaque, crushable, 2-5 mm; heavily rimed snow.\n"
                    "• SLEET (ice pellets): hard, clear, bounces, up to 5 mm; rain refrozen near the ground.\n"
                    "• HAIL: layered ice 5 mm or larger, only from cumulonimbus updrafts.\n"
                    "• VIRGA: precipitation that evaporates before reaching the ground.\n\n"
                    "WHAT REACHES THE GROUND depends on the temperature profile on a sounding. All below freezing: SNOW. A "
                    "shallow warm layer aloft and a deep cold layer near the ground: SLEET. A deep warm layer (a 'warm nose') "
                    "and only a shallow cold layer at the ground: FREEZING RAIN. Warm all the way down: RAIN. Ahead of a "
                    "warm front the bands line up: snow, then sleet, then freezing rain, then rain.\n\n"
                    "RIME is white, opaque, feathery ice from tiny droplets freezing instantly (it makes graupel). GLAZE is "
                    "clear, smooth, dense ice from larger drops that spread before freezing. Sleet is solid when it lands; "
                    "freezing rain is liquid until it hits. In U.S. usage 'sleet' means ice pellets."
                ),
                "infographic": "precip_profiles",
            },
            {
                "heading": "Hail",
                "body": (
                    "Hail needs a STRONG UPDRAFT (about 10 m/s for pea size, about 29 m/s for golf-ball hail, 45 m/s or more "
                    "for softball size), plentiful SUPERCOOLED WATER (mostly -10 to -30 C) and EMBRYOS (graupel or frozen "
                    "drops). A stone is carried up, collects droplets, falls partway, is lifted again, and spends a long time "
                    "in the growth zone, often circling the edge of the updraft (the BWER on radar). Wet growth (lots of water, "
                    "not far below freezing) makes clear ice; dry growth makes milky white ice with trapped air. The stone falls "
                    "when it is too heavy for the updraft or leaves it. Too strong an updraft can blow embryos into the anvil "
                    "before they grow; broad rotating supercell updrafts grow the biggest stones. Hail is rare in hurricanes.\n\n"
                    "SIZE is reported against objects: pea 0.25 in, penny 0.75, quarter 1.00 (the severe threshold), golf ball "
                    "1.75, hen egg 2.00 (significant severe is 2 in or more), tennis ball 2.50, baseball 2.75, softball 4.50. "
                    "Impact energy grows roughly with the fourth power of diameter. Fall speeds: quarter to golf ball 25-40 mph; "
                    "2-4 in about 45-70 mph.\n\n"
                    "WHERE: 'Hail Alley' where Colorado, Nebraska and Wyoming meet, because the freezing level is close to "
                    "cloud base on high ground and steep lapse rates give strong updrafts. Cheyenne, Wyoming, has the most hail "
                    "days of any North American city (about 9-10 a year). Records: Vivian, South Dakota, July 23, 2010: 8.0 in, "
                    "1.94 lb. A hail swath is typically 2-10 km wide. Hail suppression by cloud seeding adds many artificial ice "
                    "nuclei so stones compete for water; its effectiveness is debated."
                ),
                "infographic": "hail_sizes",
            },
            {
                "heading": "Floods",
                "body": (
                    "Floods kill more Americans in a typical year than tornadoes or lightning, and flash floods are the top "
                    "thunderstorm killer. Types:\n"
                    "• FLASH FLOOD: very heavy rain in a short time (within about 6 hours), from slow, training or "
                    "back-building storms; minutes in canyons and cities.\n"
                    "• URBAN (PLUVIAL) FLOOD: rain on impervious surfaces overwhelms drains.\n"
                    "• RIVER (FLUVIAL) FLOOD: prolonged rain or snowmelt over a watershed; days to weeks; the crest moves "
                    "downstream and can be forecast.\n"
                    "• COASTAL FLOOD: storm surge plus tide and waves.\n"
                    "• DEBRIS FLOW and MUDSLIDE: slurry of water, soil and rock down steep channels, common on wildfire burn "
                    "scars. LAHAR: volcanic mudflow.\n\n"
                    "RUNOFF depends on rain intensity (i) versus INFILTRATION CAPACITY (f): runoff rate = i - f when i > f. "
                    "Pavement, clay, frozen or saturated soil and burn scars have low capacity. Worked example: 40 mm/h for "
                    "30 minutes on soil that absorbs 15 mm/h gives (40 - 15) x 0.5 = 12.5 mm of runoff out of 20 mm; the "
                    "same 20 mm over 4 hours (5 mm/h) gives none. Long gentle rain helps drought; a downpour runs off.\n\n"
                    "A HYDROGRAPH plots stream discharge against time: rise, peak, recession limb. Urban basins have short lag "
                    "times and taller peaks. Flash-flood ingredients: high precipitable water and slow storm motion.\n\n"
                    "IMPACTS: 6 inches of moving water can knock you down, about 12 inches can float most cars, 2 feet can carry "
                    "away SUVs and trucks: 'Turn Around, Don't Drown.' More than half of flood drownings involve vehicles. "
                    "Heavy wet snow collapses roofs; a quarter inch of ice causes outages and half an inch major damage.\n\n"
                    "STATE and NATIONAL only: IDF curves show rainfall intensity by duration for each return period (intensity "
                    "drops with duration). A 100-year storm has a 1 percent chance in any year; over n years P = 1 - (1 - 1/T)^n "
                    "(26 percent in 30 years). Weibull: T = (N + 1) / m."
                ),
            },
        ],
        "word_bank": [
            ("Collision-coalescence", "Warm-cloud rain growth: falling drops merge with smaller ones."),
            ("Bergeron process", "Cold-cloud growth: vapor moves from droplets to ice crystals."),
            ("Supercooled water", "Liquid water below 0 C; the fuel for riming, hail and icing."),
            ("Riming", "Supercooled droplets freezing onto an ice particle."),
            ("Graupel", "Soft, opaque rimed snow pellets, 2-5 mm."),
            ("Sleet", "Hard, clear ice pellets from refrozen rain."),
            ("Freezing rain", "Liquid rain that freezes on contact (glaze)."),
            ("Hail", "Layered ice of 5 mm or more grown in thunderstorm updrafts."),
            ("Hail embryo", "The graupel or frozen drop a hailstone grows on."),
            ("Flash flood", "A flood within about 6 hours of very heavy rain."),
            ("Infiltration capacity", "The maximum rate soil can absorb water."),
            ("Hydrograph", "A graph of stream discharge against time."),
            ("Return period", "The average time between events of a given size."),
        ],
        "key_facts": [
            "Droplet 0.02 mm vs raindrop 2 mm (a million times the volume). Warm clouds: collision-coalescence. Cold clouds: Bergeron.",
            "Snow: cold all the way. Sleet: shallow warm layer, deep cold near ground. Freezing rain: deep warm layer, shallow cold. Graupel soft; sleet hard, clear; hail 5 mm or more.",
            "Hail needs updraft (10 m/s pea, 29 golf, 45 softball), supercooled water (-10 to -30 C) and embryos. Wet growth: clear; dry growth: milky.",
            "Severe hail: 1 in (quarter). Record: 8.0 in, Vivian SD, 2010. Hail Alley: CO, NE, WY.",
            "Runoff = i - f when i > f. Floods: flash, urban, river, coastal, debris flow. Flash floods top thunderstorm killer.",
            "6 in of moving water knocks you down; 12 in floats cars; 2 ft carries SUVs.",
        ],
        "quick_check": [
            ("Which process rains out tropical warm clouds?", "Collision-coalescence."),
            ("A deep warm layer aloft and a shallow cold layer at the surface gives what?", "Freezing rain."),
            ("What is the smallest hail that counts as severe?", "1 inch (quarter size)."),
            ("Rain falls at 30 mm/h onto soil that absorbs 10 mm/h. What is the runoff rate?", "20 mm/h."),
            ("What is a 100-year flood's chance in any year?", "1 percent."),
        ],
        "cards": [
            {
                "term": "Bergeron process",
                "badge": ("BERGERON", "ice grows", ICE),
                "analogy": "A crowd where the ice crystals steal water from neighboring droplets.",
                "explanation": "Between 0 and -40 C, vapor over ice is supersaturated when air is saturated for water, so ice crystals grow at the droplets' expense. Best near -10 to -20 C.",
                "why": "The main mid-latitude rain and snow process.",
            },
            {
                "term": "Sleet vs. freezing rain",
                "badge": ("SLEET", "vs ZR", GREEN),
                "analogy": "A frozen pellet versus a liquid that freezes on touch.",
                "explanation": "Sleet: shallow warm layer, deep cold near ground, refrozen before landing. Freezing rain: deep warm layer, shallow cold layer, freezes on contact as glaze.",
                "why": "A top question tied to soundings.",
            },
            {
                "term": "Graupel",
                "badge": ("GRAUPEL", "soft pellets", COLD),
                "analogy": "A snowflake that rolled in sugar frosting.",
                "explanation": "Soft, white, opaque pellets 2-5 mm, made by heavy riming of snow; also called snow pellets or soft hail.",
                "why": "The hail embryo and a charging ingredient.",
            },
            {
                "term": "Hailstone growth",
                "badge": ("HAIL", "5 mm +", RED),
                "analogy": "A snowball rolling up and down in a cloud, adding ice layers.",
                "explanation": "An embryo collects supercooled water in a strong updraft; clear ice in wet growth, milky ice in dry growth. It falls when too heavy for the updraft.",
                "why": "Size ties to updraft speed and supercooled water.",
            },
            {
                "term": "Flash flood",
                "badge": ("FLASH", "FLOOD", BLUE),
                "analogy": "A bathtub overflowing faster than the drain can swallow.",
                "explanation": "Rain intensity exceeds infiltration; runoff reaches streams in minutes. Training and back-building storms and burn scars are classic causes.",
                "why": "The top thunderstorm killer; most deaths involve vehicles.",
            },
            {
                "term": "Return period",
                "badge": ("100-YR", "= 1% a year", GOLD),
                "analogy": "Rolling a 100-sided die every year.",
                "explanation": "A T-year event has a 1/T chance each year. The chance of at least one in n years is 1 - (1 - 1/T)^n, which is 26 percent over 30 years for T = 100.",
                "why": "State and National calculation.",
            },
        ],
    },
    # ------------------------------------------------------------------ 15
    {
        "unit": 4,
        "name": "Meteorology: Damaging Winds",
        "description": "Downdrafts, microbursts and macrobursts, gust fronts and haboobs, squall lines and derechos, downslope winds, reading wind damage, and wind signatures on radar.",
        "goals": [
            "Explain what drives a downburst and compare microbursts with macrobursts.",
            "Describe gust fronts, haboobs and gustnadoes.",
            "State the derecho definitions and types.",
            "Tell straight-line damage from tornado damage.",
        ],
        "sections": [
            {
                "heading": "Downdrafts and downbursts",
                "body": (
                    "Most severe-weather reports are wind, not tornadoes. Three things make air sink in a storm: "
                    "PRECIPITATION LOADING (drag), EVAPORATIVE COOLING (the biggest; strongest with dry air nearby), and "
                    "MELTING of hail and graupel. A DOWNBURST is a downdraft that hits the ground and spreads out. Ted Fujita "
                    "identified them after the 1974 Super Outbreak and the 1975 Eastern Flight 66 crash at JFK.\n\n"
                    "• MICROBURST: under 4 km across; damaging wind 2-5 minutes (event 5-15 minutes); commonly 60-100+ mph; "
                    "the highest measured is 149.5 mph (Andrews AFB, 1983).\n"
                    "• MACROBURST: 4 km or more across; 5-30 minutes; up to about 130 mph; a wide swath like a weak tornado.\n"
                    "• WET microburst: heavy rain reaches the ground (humid Southeast, Plains). DRY microburst: high-based "
                    "storm over a deep dry layer; only VIRGA is visible, perhaps a ring of dust. Virga is a warning sign.\n"
                    "• HEAT BURST: a dry downdraft from a dying storm that warms by compression, raising temperature 10-20 F "
                    "in minutes at night.\n\n"
                    "AVIATION: a plane on approach meets a headwind (extra lift), then a downdraft, then a tailwind that "
                    "removes lift near the ground (Delta 191 at DFW, 1985). Airports use TDWR and LLWAS."
                ),
                "infographic": "microburst",
            },
            {
                "heading": "Gust fronts, haboobs and derechos",
                "body": (
                    "A GUST FRONT is the leading edge of a storm's rain-cooled outflow: a wind shift and gust, a temperature "
                    "drop, a pressure jump (mesohigh) and often a shelf cloud before the rain; it can run tens of km ahead. "
                    "After the storm dies the outflow boundary can persist for hours and trigger new storms. A GUSTNADO is a "
                    "brief shallow whirl on the gust front, usually not connected to the cloud and not counted as a "
                    "tornado. A HABOOB is a wall of dust pushed by a gust front or downburst over dry loose ground, thousands "
                    "of feet tall and tens of miles wide; common in the Sahara, Sudan, the Middle East and Phoenix in the "
                    "July-September monsoon; the NWS issues dust storm warnings.\n\n"
                    "A DERECHO (Spanish for 'straight', named by Gustavus Hinrichs in 1888) is a widespread, long-lived "
                    "straight-line windstorm from a fast-moving MCS made of downbursts and bow echoes.\n"
                    "• Classic (Johns and Hirt, 1987): damage swath at least 250 miles (400 km) long, gusts of 58 mph or more "
                    "along most of it and several well-separated gusts of 75 mph or more.\n"
                    "• Revised (Corfidi and others, 2016): at least about 400 miles (650 km) long and 60 miles (100 km) wide.\n"
                    "• PROGRESSIVE: one short bow echo racing along a stationary front, mostly summer. SERIAL: a long line with "
                    "several bows ahead of a strong low, spring and fall. HYBRID: both.\n"
                    "About 70 percent occur May to August (SPC: over 75 percent April to August), in the upper "
                    "Midwest-Ohio Valley and the southern Plains to mid-Mississippi Valley. Examples: June 29, 2012 (Chicago to "
                    "the Mid-Atlantic) and August 10, 2020 (Iowa, gusts to about 140 mph). They also occur in Canada, Europe "
                    "and Bangladesh (some nor'westers)."
                ),
            },
            {
                "heading": "Downslope winds, damage surveys and radar",
                "body": (
                    "DOWNSLOPE WINDS: air descends a lee slope and warms by compression (about 10 C per km).\n"
                    "• CHINOOK ('snow eater'): warm dry downslope wind on the east Rockies; can raise temperature 20-40 F in "
                    "minutes; Boulder windstorms exceed 100 mph. FOEHN is the Alpine name.\n"
                    "• SANTA ANA: warm, very dry, gusty offshore wind in southern California in fall and winter, driven by "
                    "high pressure over the Great Basin; spreads wildfires.\n"
                    "• KATABATIC: cold, dense air draining downhill off ice sheets, plateaus and snowfields (Antarctica, "
                    "Greenland, the bora of the Adriatic). Pitfall: katabatic is cold gravity drainage; Chinook, foehn and "
                    "Santa Ana are warm, compression-heated.\n\n"
                    "READING DAMAGE: straight-line (downburst) damage DIVERGES: trees and debris lie in one direction or fan "
                    "outward in a starburst. Tornado damage CONVERGES and swirls, with debris thrown in several directions.\n\n"
                    "SCALES: tornadoes and microbursts are microscale (under about 2 km); squall lines, MCSs, supercells and "
                    "sea breezes are mesoscale; jets and cyclones are synoptic.\n\n"
                    "RADAR: a BOW ECHO is a line bowed out by a strong rear-inflow jet; worst winds at the apex, a "
                    "rear-inflow notch behind it, and bookend vortices at the ends (the northern one often a rotating comma "
                    "head that can spin up brief tornadoes). A gust front shows as a thin FINE LINE of weak echo (insects "
                    "and dust). Downbursts show on velocity as DIVERGENCE: inbound and outbound velocities side by side "
                    "ALONG a radial, unlike the couplet of rotation across the beam. A descending reflectivity core often "
                    "precedes them."
                ),
            },
        ],
        "word_bank": [
            ("Downburst", "A strong downdraft that hits the ground and spreads out."),
            ("Microburst / macroburst", "Downburst under 4 km across; downburst 4 km or more across."),
            ("Heat burst", "A dry downdraft that warms by compression and brings sudden heat."),
            ("Wind shear (aviation)", "A sudden wind change that can rob a plane of lift."),
            ("Gust front", "The leading edge of a storm's cold outflow."),
            ("Gustnado", "A brief whirl on a gust front; not usually counted as a tornado."),
            ("Haboob", "A wall of dust pushed by a gust front or downburst."),
            ("Derecho", "A widespread, long-lived straight-line wind event from an MCS."),
            ("Bow echo", "A radar line bowed out by a rear-inflow jet."),
            ("Rear-inflow jet", "Descending air from the back of a squall line that drives surface winds."),
            ("Chinook / foehn", "Warm dry downslope wind."),
            ("Santa Ana", "Warm dry offshore wind of southern California."),
            ("Katabatic wind", "Cold, dense air draining downhill."),
        ],
        "key_facts": [
            "Microburst: under 4 km, 2-5 min, often over 100 mph. Macroburst: 4 km or more, 5-30 min, up to about 130 mph.",
            "Downdraft drivers: precipitation loading, evaporative cooling (biggest), melting. Virga warns of dry microbursts.",
            "Aircraft in a microburst: headwind, downdraft, tailwind. Detected by TDWR and LLWAS.",
            "Gust front: wind shift, temperature drop, pressure jump, shelf cloud. Haboob: dust wall. Gustnado: not a tornado.",
            "Derecho: classic 250 mi (400 km), 58 mph+ with several 75 mph+; revised 400 mi (650 km) by 60 mi (100 km). Progressive, serial, hybrid. May to August.",
            "Wind damage diverges; tornado damage converges. Chinook/Santa Ana warm; katabatic cold.",
        ],
        "quick_check": [
            ("What drives most of the downdraft in a dry microburst?", "Evaporative cooling of falling rain (virga) into dry air."),
            ("How wide is a microburst?", "Under 4 km (2.5 miles)."),
            ("Which type of derecho moves along a stationary front in summer?", "The progressive derecho."),
            ("How does radar show a downburst on velocity?", "Divergence: inbound and outbound winds side by side along a radial."),
            ("What is the difference between a Chinook and a katabatic wind?", "A Chinook is warm and dry (compression heating); a katabatic wind is cold, dense drainage."),
        ],
        "cards": [
            {
                "term": "Microburst",
                "badge": ("MICRO", "<4 km", RED),
                "analogy": "A water balloon bursting on a table: air spreads out in all directions.",
                "explanation": "A downburst under 4 km across with 2-5 minutes of damaging wind, sometimes over 100 mph. Wet ones carry rain; dry ones show only virga.",
                "why": "Deadly to aircraft near airports.",
            },
            {
                "term": "Gust front",
                "badge": ("GUST", "front", COLD),
                "analogy": "The cold breeze that rushes ahead of the storm.",
                "explanation": "Leading edge of rain-cooled outflow: wind shift and gust, temperature drop, pressure jump, often a shelf cloud. Appears as a radar fine line.",
                "why": "Triggers new storms and strong straight-line wind.",
            },
            {
                "term": "Haboob",
                "badge": ("HABOOB", "dust wall", GOLD),
                "analogy": "A sandstorm pushed along by a storm's cold breath.",
                "explanation": "A wall of dust pushed by a gust front or downburst over dry ground; common in Arizona's July-September monsoon and the Sahara.",
                "why": "Highway pileups; NWS dust storm warnings.",
            },
            {
                "term": "Derecho",
                "badge": ("DERECHO", "250 mi+", WARM),
                "analogy": "A traveling swarm of microbursts.",
                "explanation": "A long swath of wind damage from a fast-moving MCS: classic 250 miles with gusts of 58 mph or more; revised 400 miles by 60 miles. Usually a bow echo, most in May to August.",
                "why": "A damage outcome, not a storm shape.",
            },
            {
                "term": "Bow echo",
                "badge": ("BOW", "rear-inflow", PURPLE),
                "analogy": "A drawn bow pushed forward by a wind at its back.",
                "explanation": "A radar line bowed out by the rear-inflow jet; worst winds at the apex; bookend vortices at the ends can spawn brief tornadoes.",
                "why": "The usual radar sign of a wind event or derecho.",
            },
            {
                "term": "Wind vs tornado damage",
                "badge": ("DIVERGE", "vs converge", GREEN),
                "analogy": "A starburst versus a whirlpool.",
                "explanation": "Straight-line damage fans out in one direction; tornado damage points inward and swirls, with debris thrown in several directions.",
                "why": "How surveyors decide what happened.",
            },
        ],
    },
    # ------------------------------------------------------------------ 16
    {
        "unit": 4,
        "name": "Meteorology: Tornadoes & Waterspouts",
        "description": "How tornadoes form, non-supercell tornadoes and look-alikes, the life cycle, statistics and records, waterspouts, the F and EF scales, and tornadoes on radar.",
        "goals": [
            "Describe supercell tornadogenesis and the role of the RFD.",
            "Separate landspouts, gustnadoes, dust devils and tornadoes.",
            "Rate a tornado on the EF scale and know why it replaced the F scale.",
            "Recognize tornado signatures on radar.",
        ],
        "sections": [
            {
                "heading": "How tornadoes form",
                "body": (
                    "A TORNADO is a violently rotating column of air in contact with the ground and attached to a cumuliform "
                    "cloud. The funnel is condensation plus debris; a FUNNEL CLOUD has not reached the ground; a WATERSPOUT "
                    "is a tornado over water.\n\n"
                    "INGREDIENTS: high CAPE, strong deep-layer shear, strong low-level shear (large storm-relative helicity, "
                    "clockwise-curved hodograph in the lowest km), a LOW cloud base (humid low levels), and a trigger (dryline, "
                    "front, warm front, outflow boundary). The U.S. leads the world because warm moist Gulf air, dry desert air "
                    "and cold Canadian air meet over flat land under a strong jet stream.\n\n"
                    "SUPERCELL TORNADOGENESIS: (1) shear makes horizontal spin; the updraft tilts and stretches it into a "
                    "mesocyclone; (2) the RFD descends, wraps around the mesocyclone and carries spin down to the ground; "
                    "(3) the updraft stretches the near-ground spin so the column narrows and spins faster (angular "
                    "momentum); a wall cloud forms and the clear slot wraps around; (4) the tornado forms near the "
                    "RFD-updraft boundary, usually at the tip of the hook on the southwest flank. Most mesocyclones never make "
                    "a tornado; too-cold RFDs and weak low-level shear prevent them.\n\n"
                    "In the core the pressure-gradient force balances the centrifugal force (CYCLOSTROPHIC balance; Coriolis is "
                    "negligible, so they can spin either way though over 95 percent in the Northern Hemisphere are "
                    "cyclonic). A probe at Manchester, SD (2003) measured a drop of about 100 hPa (3 inHg). The low "
                    "pressure makes the funnel, but the damage comes from wind and debris, not from the pressure drop; opening "
                    "windows does nothing.\n\n"
                    "NON-SUPERCELL TORNADOES: LANDSPOUTS stretch spin along a boundary under a growing cumulus without a "
                    "mesocyclone (thin, rope-like, EF0-EF1). Squall-line and bow-echo tornadoes form on the leading edge and in "
                    "bookend vortices (brief, rain-wrapped). Tropical-cyclone tornadoes form in outer rainbands, mostly the "
                    "right-front quadrant. NOT TORNADOES: GUSTNADOES; DUST DEVILS (clear-sky, hot days, not tied to a "
                    "cloud); fire whirls."
                ),
            },
            {
                "heading": "Life cycle, shapes and statistics",
                "body": (
                    "FIVE STAGES (NWS): (1) DUST-WHIRL: debris swirls below a short funnel that has not reached the ground, "
                    "but damage can already occur; (2) ORGANIZING: the funnel descends and strengthens; (3) MATURE: widest and "
                    "strongest, most damage; (4) SHRINKING: the funnel narrows and tilts as cold RFD air cuts off the warm "
                    "inflow; (5) DECAYING (ROPE): thin, twisted, breaking up. A supercell may then make a new tornado "
                    "(cyclic tornadogenesis), leaving a family of tracks.\n\n"
                    "SHAPES: rope, cone, stovepipe, wedge. A MULTIPLE-VORTEX tornado holds two or more suction vortices "
                    "orbiting the main circulation (narrow streaks of extreme damage). A SATELLITE tornado orbits a larger one.\n\n"
                    "STATISTICS: about 1,200 tornadoes a year in the U.S. (Canada second, about 60-100). Typical: under 10 "
                    "minutes, about 150 m wide, about 5 miles long, about 30 mph. 75-80 percent are EF0-EF1, about 20 percent EF2-EF3 "
                    "and 1-2 percent EF4-EF5, which cause about two-thirds of deaths. Records: widest, El Reno, OK, May 31, "
                    "2013, 2.6 miles; longest and deadliest U.S., the Tri-State tornado of March 18, 1925, 219 miles and 695 "
                    "deaths; deadliest modern U.S., Joplin, MO, May 22, 2011, EF5, 158 direct deaths; deadliest in the "
                    "world, Bangladesh, April 26, 1989, about 1,300. Mobile radar measured about 300 mph in the 1999 "
                    "Bridge Creek-Moore F5.\n\n"
                    "WHERE and WHEN: Tornado Alley (southern and central Plains) peaks in May and June. DIXIE ALLEY (Mississippi, "
                    "Alabama, Tennessee, Arkansas, Louisiana, Georgia) has more early-spring, late-fall and night tornadoes, "
                    "faster storms and more mobile homes, so they are deadlier. The national peak is May, the seasonal peak "
                    "moves from the Gulf Coast north to the northern Plains by June-July. Most occur 3-9 p.m. and move "
                    "southwest to northeast; night tornadoes are deadlier. Florida has many tornadoes for its size, but most are "
                    "weak."
                ),
            },
            {
                "heading": "Waterspouts and the F and EF scales",
                "body": (
                    "WATERSPOUTS: FAIR-WEATHER waterspouts form from the water up under growing cumulus in light wind, "
                    "without a mesocyclone; usually weak and short-lived; the Florida Keys are the most active U.S. area; "
                    "also Gulf, Mediterranean, Adriatic and the Great Lakes in late summer and fall. TORNADIC waterspouts are "
                    "true supercell tornadoes over water or ones that move off land; they can be strong. Fair-weather ones "
                    "pass five stages: dark spot, spiral pattern, spray ring, mature vortex, decay. Waterspouts that move "
                    "ashore count as tornadoes.\n\n"
                    "RATING: tornadoes are rated after the event from DAMAGE, not measured wind. Fujita introduced the F scale "
                    "in 1971. The ENHANCED FUJITA (EF) scale replaced it on February 1, 2007, because the F scale ignored "
                    "construction quality, had few damage indicators and overstated winds. The EF scale uses 28 DAMAGE "
                    "INDICATORS, each with degrees of damage and expected 3-second gust speeds; surveyors assign the highest "
                    "supported rating. EF0 65-85 mph, EF1 86-110, EF2 111-135, EF3 136-165, EF4 166-200, EF5 over 200 (old "
                    "F5 was 261-318 mph). No F6 was ever assigned. EF-U means unrated (nothing to damage). Use the "
                    "scale that matches the date: 1974 Xenia is an F5; 2011 Joplin and Hackleburg are EF5. The Saffir-Simpson "
                    "scale, by contrast, rates hurricanes by wind first.\n\n"
                    "Worked example: 200 km/h = 124 mph, which is EF2 (111-135 mph).\n\n"
                    "ON RADAR: a HOOK ECHO on the right-rear flank; a DEBRIS BALL at the hook tip; an inflow notch and BWER. "
                    "On velocity, a tight COUPLET of inbound and outbound winds side by side across the beam; a small intense one "
                    "with gate-to-gate shear is a TORNADIC VORTEX SIGNATURE (TVS), which does not prove a tornado is on the "
                    "ground. Use storm-relative velocity. A pocket of very low correlation coefficient (below about 0.8) at the "
                    "couplet is a TORNADO DEBRIS SIGNATURE (TDS): near-confirmation of a damaging tornado. Far from the radar the "
                    "beam overshoots low-level rotation, so spotters matter. A TORNADO WARNING is issued for a reported "
                    "tornado or radar-indicated rotation; average lead time is about 8-13 minutes."
                ),
                "infographic": "ef_scale",
            },
        ],
        "word_bank": [
            ("Tornado", "A violently rotating column of air touching the ground beneath a cumuliform cloud."),
            ("Funnel cloud", "A rotating condensation funnel that has not reached the ground."),
            ("Tornadogenesis", "The formation of a tornado."),
            ("Cyclostrophic balance", "Pressure-gradient force balancing centrifugal force in a tornado core."),
            ("Landspout", "A non-supercell tornado that stretches spin under a growing cumulus."),
            ("Dust devil", "A clear-sky rotating thermal; not a tornado."),
            ("Multiple-vortex tornado", "A tornado with two or more small vortices orbiting inside it."),
            ("Dixie Alley", "The Southeast tornado region with more night and mobile-home deaths."),
            ("Waterspout", "A tornado over water; fair-weather or tornadic."),
            ("EF scale", "The damage-based tornado rating in use since Feb. 1, 2007."),
            ("Damage indicator (DI)", "A structure or tree type used to rate damage on the EF scale."),
            ("TVS", "Tornadic vortex signature: a tight velocity couplet."),
            ("TDS", "Tornado debris signature: low correlation coefficient at the couplet."),
        ],
        "key_facts": [
            "Tornadogenesis: shear spin, tilted and stretched by the updraft; RFD carries spin to the ground; stretching tightens it. Forms at the hook tip, southwest flank.",
            "Core pressure drop about 100 hPa (Manchester SD, 2003). Damage is from wind and debris, not pressure.",
            "Not tornadoes: gustnadoes, dust devils, fire whirls. Landspouts are tornadoes.",
            "About 1,200 a year in the U.S.; 75-80% EF0-EF1; EF4-EF5 are 1-2% but two-thirds of deaths. Peak May, 3-9 p.m., SW to NE.",
            "Records: Tri-State 1925 (219 mi, 695 deaths); El Reno 2013 (2.6 mi wide); Joplin 2011 (158 deaths); Bangladesh 1989 (about 1,300).",
            "EF scale: 28 DIs, 3-s gusts; EF0 65-85, EF1 86-110, EF2 111-135, EF3 136-165, EF4 166-200, EF5 over 200. Replaced F scale Feb. 1, 2007.",
        ],
        "quick_check": [
            ("What does the RFD contribute to tornadogenesis?", "It wraps around the mesocyclone and carries spin to the ground, tightening it."),
            ("Is a gustnado a tornado?", "Usually not; it is a brief whirl along a gust front, not connected to the cloud."),
            ("What rating is a 124 mph tornado?", "EF2 (111-135 mph)."),
            ("Which kind of waterspout is a supercell tornado over water?", "A tornadic waterspout."),
            ("What does a low correlation coefficient at a velocity couplet mean?", "Lofted debris: a tornado debris signature."),
        ],
        "cards": [
            {
                "term": "Tornadogenesis",
                "badge": ("FORM", "RFD + stretch", RED),
                "analogy": "A skater pulling in her arms to spin faster.",
                "explanation": "Shear spin is tilted and stretched by the updraft, the RFD carries it to the ground, and stretching narrows and speeds it. It forms near the hook tip on the southwest flank.",
                "why": "The core process question.",
            },
            {
                "term": "Landspout",
                "badge": ("LANDSPOUT", "no meso", GREEN),
                "analogy": "A fair-weather waterspout on land.",
                "explanation": "A non-supercell tornado where a growing cumulus stretches spin along a boundary. Thin, rope-like, usually EF0-EF1.",
                "why": "Separates supercell from non-supercell tornadoes.",
            },
            {
                "term": "Dust devil vs. tornado",
                "badge": ("DEVIL", "not a tornado", GOLD),
                "analogy": "A hot-day whirl rising from the ground, not hanging from a cloud.",
                "explanation": "A rotating thermal in clear sky over hot dry ground, not attached to a cloud, no stronger than the weakest tornadoes.",
                "why": "A classic false match.",
            },
            {
                "term": "EF scale",
                "badge": ("EF0-EF5", "damage", WARM),
                "analogy": "A survey of the wreckage, not a speedometer.",
                "explanation": "Rated by 28 damage indicators with expected 3-second gusts. Replaced the F scale on Feb. 1, 2007. EF-U if nothing to damage.",
                "why": "Use the right scale for the date.",
            },
            {
                "term": "Dixie Alley",
                "badge": ("DIXIE", "deadlier", PURPLE),
                "analogy": "The same storms, harder to see and flee.",
                "explanation": "The Southeast has more cool-season and night tornadoes, faster storm motion, more mobile homes, and more rain-, tree- and hill-hidden tornadoes.",
                "why": "Explains regional death tolls.",
            },
            {
                "term": "Tornado debris signature",
                "badge": ("TDS", "low CC", ICE),
                "analogy": "A radar echo made of splinters instead of raindrops.",
                "explanation": "A pocket of very low correlation coefficient (below about 0.8) at the couplet and hook: near-confirmation of a damaging tornado.",
                "why": "Radar proof of a tornado on the ground.",
            },
        ],
    },
]
