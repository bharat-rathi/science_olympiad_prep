"""Unit 2 -- Observing & Forecasting: instruments and networks, Doppler
radar (reflectivity, beam, velocity, dual-pol, signatures), satellite
imagery, surface maps / station models / METAR, and hodographs, meteograms
and computer models. Same lesson-chapter format as lessons_unit1.py.
"""

from app.content.meteorology.svg import BLUE, COLD, GOLD, GREEN, ICE, PURPLE, RED, WARM

UNIT2 = [
    # ------------------------------------------------------------------ 5
    {
        "unit": 2,
        "name": "Meteorology: Weather Instruments & Observing Networks",
        "description": "What each instrument measures and how it works, from barometers and anemometers to radiosondes, plus ASOS, mesonets, buoys, aircraft, spotters and the Beaufort wind scale.",
        "goals": [
            "Match each weather instrument to the variable it measures and how it works.",
            "Explain radiosondes, rawinsondes, dropsondes and pibals.",
            "Compare the observing platforms by strength and limitation.",
            "Use the Beaufort scale to estimate wind force.",
        ],
        "sections": [
            {
                "heading": "Who observes the weather?",
                "body": (
                    "Every forecast starts with observations. A useful split: IN SITU instruments touch the air they measure "
                    "(thermometers, radiosondes, buoys), while REMOTE sensors measure from a distance. Remote sensors are "
                    "ACTIVE if they send out their own energy and time the echo (radar, lidar, wind profilers) and PASSIVE "
                    "if they record energy that is already there (satellite imagers).\n\n"
                    "• ASOS (Automated Surface Observing System): about 900 stations, mostly at airports, run by the NWS, the "
                    "FAA and the Defense Department. They report in METAR code. AWOS is a similar FAA or state system at "
                    "smaller airports. Limit: stations are tens of kilometers apart, so small storms slip between them.\n"
                    "• MESONETS: dense regional networks (the Oklahoma Mesonet has about 120 sites) reporting every few "
                    "minutes. They catch gust fronts, drylines and outflow boundaries that ASOS misses.\n"
                    "• RADIOSONDES: balloons launched twice a day (00 and 12 UTC) at about 90 U.S. sites. The only routine "
                    "view of the vertical profile.\n"
                    "• BUOYS: air and sea temperature, wind, pressure and waves over open water; they track hurricanes and "
                    "nor'easters at sea.\n"
                    "• AIRCRAFT: airliners report temperature and wind; Hurricane Hunters fly into storms and drop "
                    "dropsondes.\n"
                    "• DOPPLER RADAR and SATELLITES: the next chapters.\n"
                    "• STORM SPOTTERS (the NWS SKYWARN program): trained volunteers who report tornadoes, hail size, wind "
                    "damage and flooding. A spotter's report of a tornado on the ground is enough for a tornado warning, "
                    "because radar can't see the lowest part of a storm far away."
                ),
                "infographic": "observing_platforms",
            },
            {
                "heading": "Instrument matching",
                "body": (
                    "Tests love 'which instrument measures X?' questions. Learn the variable, the principle and the unit.\n\n"
                    "• TEMPERATURE: thermometer (liquid expands, or electrical resistance changes). Units F or C.\n"
                    "• PRESSURE: mercury barometer, aneroid barometer, barograph (aneroid with a pen on a rotating drum), "
                    "altimeter (aneroid marked in feet). Rising pressure usually means clearing; falling means an approaching "
                    "low or front.\n"
                    "• WIND SPEED: anemometer. Cup anemometers spin faster in stronger wind; a propeller (aerovane) "
                    "anemometer has a propeller on a vane; a sonic anemometer times ultrasonic pulses and has no moving "
                    "parts. WIND DIRECTION: wind vane, which points INTO the wind, so it reports where the wind comes FROM.\n"
                    "• HUMIDITY: hygrometer (old ones use a human hair that lengthens as RH rises; modern ones use a film "
                    "whose electrical properties change); sling psychrometer; chilled-mirror dew-point hygrometer.\n"
                    "• RAINFALL: a standard 8-inch rain gauge funnels rain into a tube with one-tenth the area, so depth is "
                    "magnified 10 times. A tipping-bucket gauge tips every 0.01 inch and records rate and total. A weighing "
                    "gauge weighs everything, so it handles snow and hail. A SNOW BOARD is a flat white board cleared after "
                    "each measurement to measure new snow depth. A DISDROMETER measures drop size and fall speed.\n"
                    "• CLOUD BASE: ceilometer (a timed laser pulse). VISIBILITY: forward-scatter sensor (the ASOS type) or a "
                    "transmissometer (runway visual range). SUNLIGHT: pyranometer (W/m2).\n"
                    "• WINDS ALOFT: wind profiler (a vertically pointing Doppler radar; about 50 MHz reaches highest, about "
                    "915 MHz covers only the lowest few kilometers in fine detail) and sodar (the same with sound).\n"
                    "• LIGHTNING: ground sensors pick up the radio waves and triangulate."
                ),
            },
            {
                "heading": "Balloons: radiosonde, rawinsonde, dropsonde, pibal",
                "body": (
                    "• A RADIOSONDE is a small battery-powered instrument package under a hydrogen or helium balloon. It "
                    "measures pressure, temperature and humidity (dew point is computed) and radios them down as it rises "
                    "about 5 m/s. After about two hours, at 30-35 km, the balloon bursts and the package parachutes down. "
                    "It does not measure precipitation, cloud type or albedo.\n"
                    "• A RAWINSONDE is a radiosonde that is also TRACKED (now by GPS) so the drift gives wind speed and "
                    "direction at every level. Almost every modern sounding is a rawinsonde.\n"
                    "• A DROPSONDE is a radiosonde dropped from an aircraft on a parachute, measuring the profile from the "
                    "plane to the sea. Hurricane Hunters use them.\n"
                    "• An OZONESONDE adds an ozone sensor.\n"
                    "• A PILOT BALLOON (PIBAL) has no instruments: it is filled to rise at a known rate and followed with a "
                    "THEODOLITE (a surveying telescope that reads elevation angle and direction). The known rise rate gives "
                    "height; the changing angles give wind speed and direction. Pibals fail once the balloon enters cloud.\n\n"
                    "WORKED EXAMPLE (pressure tendency): a barometer reads 1001.2 hPa and, 3 hours later, 1006.5 hPa. The "
                    "change is +5.3 hPa in 3 hours, about 1.8 hPa per hour: a strong rise, typical after a cold front as "
                    "dense cold air arrives and skies clear. (A station model would plot +53.)\n\n"
                    "WHO INVENTED WHAT: Galileo's thermoscope (about 1593), Torricelli's mercury barometer (1643), "
                    "Fahrenheit's mercury thermometer (1714), Saussure's hair hygrometer (1783), Robinson's cup "
                    "anemometer (1846), Watson-Watt's radar (1935)."
                ),
            },
            {
                "heading": "The Beaufort wind scale",
                "body": (
                    "The Beaufort scale estimates wind force by eye, without an instrument, from the effects on the sea or "
                    "on land. Admiral Francis Beaufort devised it for sailors in 1805. It runs from Force 0 to Force 12.\n\n"
                    "• Force 0, calm: smoke rises straight up; the sea is a mirror.\n"
                    "• Force 3, gentle breeze (7-10 kt): leaves and twigs in constant motion; scattered whitecaps.\n"
                    "• Force 5, fresh breeze (17-21 kt): small trees sway; many whitecaps.\n"
                    "• Force 7, near gale (28-33 kt): whole trees move; hard to walk against the wind.\n"
                    "• Force 8, gale (34-40 kt): twigs break off trees. This is also the tropical-storm threshold and the "
                    "gale-warning threshold.\n"
                    "• Force 10, storm (48-55 kt): trees uprooted; considerable damage.\n"
                    "• Force 12, hurricane force (64 kt or more, 74 mph): widespread destruction; the sea is white with foam. "
                    "64 kt is also the hurricane threshold.\n\n"
                    "Ocean waves grow with wind speed, with how long the wind blows (DURATION), and with the open-water "
                    "distance it blows over (FETCH). Long-period SWELL is waves that have traveled away from the storm that "
                    "made them.\n\n"
                    "Unit reminders: 1 knot = 1.15 mph = 0.514 m/s."
                ),
            },
        ],
        "word_bank": [
            ("In situ", "Measured by an instrument that touches the air it measures."),
            ("Remote sensing", "Measuring from a distance with radiation, like radar and satellites."),
            ("Active / passive sensor", "Active sends out its own energy and times the echo; passive records energy already there."),
            ("ASOS", "Automated Surface Observing System: the airport weather stations that report METARs."),
            ("Mesonet", "A dense regional network of surface weather stations."),
            ("Radiosonde", "A balloon-borne package measuring pressure, temperature and humidity."),
            ("Rawinsonde", "A radiosonde that is tracked, so it also gives wind."),
            ("Dropsonde", "A radiosonde dropped by parachute from an aircraft."),
            ("Pibal", "A pilot balloon with no instruments, followed by theodolite to find winds."),
            ("Anemometer", "Measures wind speed; a wind vane measures direction."),
            ("Disdrometer", "Measures the size and fall speed of raindrops."),
            ("Ceilometer", "Measures cloud-base height with a laser."),
            ("SKYWARN", "The NWS volunteer storm-spotter program."),
            ("Beaufort scale", "A 0-12 scale estimating wind force from its effects."),
        ],
        "key_facts": [
            "ASOS ~900 airport stations (METAR). Mesonets are denser. Radiosondes launch 00 and 12 UTC at ~90 U.S. sites.",
            "Radar and lidar are active; satellite imagers are passive. A wind vane points into the wind (reports where wind comes from).",
            "Rain gauge: funnel to a tube 1/10 the area (10x magnification). Tipping bucket tips every 0.01 in. Weighing gauge handles snow.",
            "Radiosonde: pressure, temperature, humidity. Rawinsonde adds wind (tracked). Dropsonde from aircraft. Pibal + theodolite: winds, fails in cloud.",
            "Ceilometer = cloud base; disdrometer = drop size; pyranometer = sunlight; transmissometer = visibility.",
            "Beaufort: Force 8 = 34 kt (gale and tropical storm); Force 12 = 64 kt+ (hurricane). 1 kt = 1.15 mph.",
            "Pressure rising = clearing; falling = approaching low or front. Torricelli 1643, Fahrenheit 1714.",
        ],
        "quick_check": [
            ("Which instrument measures cloud-base height?", "A ceilometer."),
            ("A wind vane points toward the northwest. Where is the wind coming from?", "The northwest (a vane points into the wind)."),
            ("What is the difference between a radiosonde and a rawinsonde?", "A rawinsonde is tracked (GPS), so it also measures wind."),
            ("Why do mesonets matter for storms?", "They are dense and report every few minutes, so they catch gust fronts and drylines ASOS misses."),
            ("Beaufort Force 12 is how fast?", "64 knots (74 mph) or more: hurricane force."),
        ],
        "cards": [
            {
                "term": "Radiosonde",
                "badge": ("SONDE", "balloon data", COLD),
                "analogy": "A weather station that hitchhikes up on a balloon.",
                "explanation": "A balloon-borne package that radios pressure, temperature and humidity as it rises about 5 m/s to 30-35 km. Launched at 00 and 12 UTC. Add GPS tracking for winds and it is a rawinsonde.",
                "why": "It is the only routine vertical profile and the source of every sounding diagram.",
            },
            {
                "term": "Active vs. passive remote sensing",
                "badge": ("ACTIVE", "vs passive", PURPLE),
                "analogy": "A flashlight (active) versus your eyes in sunlight (passive).",
                "explanation": "Active sensors (radar, lidar, wind profilers) send energy and time the echo. Passive sensors (satellite imagers) measure energy that is already there, reflected or emitted.",
                "why": "A standard classification question.",
            },
            {
                "term": "Tipping-bucket gauge",
                "badge": ("0.01 in", "per tip", ICE),
                "analogy": "A seesaw that clicks every time a small cup fills.",
                "explanation": "Rain fills a small bucket that tips every 0.01 inch and sends an electronic pulse, so it records both total and rate. A standard gauge magnifies depth 10 times; a weighing gauge also handles snow.",
                "why": "Instrument-to-variable matching is common on tests.",
            },
            {
                "term": "Anemometer vs. wind vane",
                "badge": ("SPEED", "vs direction", GREEN),
                "analogy": "A speedometer versus a compass.",
                "explanation": "An anemometer (cup, propeller or sonic) measures wind speed. A wind vane points into the wind and shows the direction it comes from.",
                "why": "A classic trap: direction is where the wind comes FROM.",
            },
            {
                "term": "Pibal",
                "badge": ("PIBAL", "theodolite", WARM),
                "analogy": "Following a kite with a telescope to see how windy it is up high.",
                "explanation": "An uninstrumented balloon with a known rise rate, tracked by theodolite for angle. Its changing position gives wind speed and direction aloft. It fails in cloud.",
                "why": "A low-tech wind-aloft method still used where radiosondes are unavailable.",
            },
            {
                "term": "Beaufort scale",
                "badge": ("0-12", "wind force", GOLD),
                "analogy": "A wind report card based on what it does to trees and waves.",
                "explanation": "Force 0 (calm) to 12 (hurricane force, 64 kt or more). Force 8 starts at 34 kt, the gale and tropical-storm threshold.",
                "why": "It links descriptions of effects to speeds in knots.",
            },
        ],
    },
    # ------------------------------------------------------------------ 6
    {
        "unit": 2,
        "name": "Meteorology: Doppler Radar -- Reflectivity, Beam & Velocity",
        "description": "How NEXRAD works, the dBZ scale, base vs. composite reflectivity, beam height, artifacts, and reading Doppler velocity, couplets and storm-relative motion.",
        "goals": [
            "Explain what a Doppler radar measures and how NEXRAD (WSR-88D) scans.",
            "Use the dBZ scale and say what each range means.",
            "Explain why the beam rises with distance and what artifacts result.",
            "Read inbound/outbound velocity patterns and calculate rotational velocity.",
        ],
        "sections": [
            {
                "heading": "How weather radar works",
                "body": (
                    "RADAR means RAdio Detection And Ranging. A weather radar is an ACTIVE sensor: the antenna sends a "
                    "short pulse of microwave energy, then listens. Targets in the beam (raindrops, snowflakes, hail, but "
                    "also insects, birds, dust and buildings) scatter some energy back. Three things are measured:\n\n"
                    "• RANGE: from the time of the round trip, r = c x t / 2.\n"
                    "• INTENSITY (reflectivity): how much power comes back; it depends on the number and especially the "
                    "SIZE of the targets.\n"
                    "• RADIAL VELOCITY: the DOPPLER SHIFT, the small frequency change caused by targets moving toward (higher "
                    "frequency) or away from (lower) the antenna.\n\n"
                    "The U.S. network is NEXRAD, made of about 160 WSR-88D radars (Weather Surveillance Radar, 1988, Doppler). "
                    "They are S-band radars, wavelength about 10 cm, which is barely weakened by heavy rain, so they can see "
                    "through one storm to the next. The radar transmits for only about 7 seconds in a whole hour and listens "
                    "the rest. The FAA's TDWR radars (C-band, 5 cm, at about 45 big airports) detect microbursts and wind "
                    "shear near runways.\n\n"
                    "The radar spins 360 degrees at one tilt, then tilts up and repeats. The set of tilts is a VOLUME "
                    "COVERAGE PATTERN (VCP): in severe weather about 14 angles from 0.5 to 19.5 degrees every 4-5 minutes; "
                    "'clear-air mode' uses fewer tilts and turns slower, to see weak echoes such as light snow."
                ),
            },
            {
                "heading": "Reflectivity and the dBZ scale",
                "body": (
                    "The reflectivity factor is Z = the sum of (drop diameter) to the sixth power. That sixth power matters: "
                    "ONE 6 mm drop returns as much as 64 drops of 3 mm (2^6 = 64), so a few big drops or hailstones dominate "
                    "the echo. Liquid water also returns about five times more power than ice of the same size, so dry snow "
                    "looks weak while melting snowflakes and water-coated hail look strong.\n\n"
                    "Z spans an enormous range, so radar uses a logarithmic scale: dBZ = 10 x log10(Z). Every +10 dBZ is 10 "
                    "times more returned power; +3 dBZ is about double.\n\n"
                    "• below about 15 dBZ: clear-air returns, drizzle, very light snow\n"
                    "• 15-30: light rain or moderate snow\n"
                    "• 30-40: moderate rain\n"
                    "• 40-50: heavy rain; thunderstorm cores begin\n"
                    "• 50-60: very heavy rain, possibly small hail\n"
                    "• 60-65: very heavy rain and hail likely\n"
                    "• above 65: large hail almost certain\n\n"
                    "WORKED EXAMPLE: a 60 dBZ core inside 30 dBZ rain differs by 30 dB, which is 10^3 = 1,000 times the "
                    "returned power, mostly because of large hail, not 1,000 times more water.\n\n"
                    "REFLECTIVITY PRODUCTS:\n"
                    "• BASE REFLECTIVITY: one tilt, usually the lowest (0.5 degrees).\n"
                    "• COMPOSITE REFLECTIVITY: the highest value in the whole column above each point. It reveals hail cores "
                    "aloft but hides low-level structure such as the hook.\n"
                    "• ECHO TOPS: height of the highest echo; tops near the tropopause mean strong updrafts.\n"
                    "• VIL (vertically integrated liquid): estimated liquid water in the column in kg/m2; very high VIL "
                    "suggests large hail.\n"
                    "• PRECIPITATION ESTIMATES: reflectivity converted to rain rate with Z = 300 x R^1.4. Hail makes the radar "
                    "overestimate rain.\n\n"
                    "To see which way rain moves, loop the reflectivity images."
                ),
                "infographic": "dbz_scale",
            },
            {
                "heading": "How the beam travels, and artifacts",
                "body": (
                    "The WSR-88D beam is about 1 degree wide, so it spreads with distance (about 1.7 km wide at 100 km, 3.5 "
                    "km at 200 km). It also RISES with range, because Earth curves away beneath a beam that goes nearly "
                    "straight. The center of the 0.5-degree beam is about 1.5 km above the radar at 100 km and about 4 km at "
                    "200 km. The formula is h = r sin(angle) + r^2 / (2 x 4/3 x 6371 km).\n\n"
                    "WORKED EXAMPLE: at r = 150 km and 0.5 degrees, h = 1.31 + 1.32 = about 2.6 km (8,600 ft). A tornado "
                    "circulation in the lowest kilometer is invisible there.\n\n"
                    "So: far from the radar, low features are OVERSHOT and storms look weaker; right above the radar there is "
                    "a CONE OF SILENCE; hills and buildings cause BEAM BLOCKAGE (a wedge-shaped shadow).\n\n"
                    "REFRACTION: super-refraction (an inversion bends the beam down) can trap the beam in a duct and make it "
                    "hit the ground, giving false echoes called ANOMALOUS PROPAGATION (AP). Sub-refraction bends it less than "
                    "normal, so it overshoots even more.\n\n"
                    "ARTIFACTS: GROUND CLUTTER (permanent speckles near the radar, near-zero velocity); AP (speckled echoes "
                    "that don't move, mostly at night); BIOLOGICAL targets (birds, insects; 'roost rings' at dawn); the "
                    "BRIGHT BAND (melting snow looks like heavy rain at the melting level); RANGE FOLDING (an echo from an "
                    "earlier pulse placed at the wrong range); VELOCITY ALIASING (speed exceeds the Nyquist limit and wraps "
                    "from strong inbound to strong outbound); and the THREE-BODY SCATTER SPIKE from large hail. The 'Doppler "
                    "dilemma' is that you cannot remove both range folding and aliasing at once."
                ),
                "infographic": "radar_beam",
            },
            {
                "heading": "Reading Doppler velocity",
                "body": (
                    "BASE VELOCITY shows only the part of the motion toward or away from the radar. Standard colors: green "
                    "(cool) = INBOUND (toward the radar), red (warm) = OUTBOUND (away). Motion straight across the beam reads "
                    "zero, however fast it is. The line of zeros is the ZERO ISODOP.\n\n"
                    "WIND DIRECTION near the radar: the wind blows from the strong green side toward the strong red side, and "
                    "the zero isodop through the radar is perpendicular to the wind. Green to the southwest and red to the "
                    "northeast means a southwest wind. An S-shaped zero line means winds veer with height (warm advection); a "
                    "backward S means they back (cold advection).\n\n"
                    "PATTERNS:\n"
                    "• Inbound and outbound SIDE BY SIDE (a couplet): rotation. Cyclonic rotation in the Northern Hemisphere "
                    "has inbound on the left and outbound on the right, as seen from the radar.\n"
                    "• In line along the beam, nearer inbound and farther outbound: DIVERGENCE (a downburst).\n"
                    "• Nearer outbound and farther inbound: CONVERGENCE (a gust front or inflow).\n"
                    "• A MESOCYCLONE is a broad couplet 2-10 km across. A TORNADIC VORTEX SIGNATURE (TVS) is a much smaller, "
                    "very strong couplet in adjacent gates (gate-to-gate shear). Neither proves a tornado is on the ground.\n\n"
                    "STORM-RELATIVE VELOCITY (SRM) subtracts the storm's own motion so rotation stands out; judge rotation on "
                    "SRM and actual wind speed on base velocity. VAD WIND PROFILES use velocity around the radar to estimate "
                    "wind at each height, like a radar-made hodograph.\n\n"
                    "ROTATIONAL VELOCITY: Vrot = (|Vout| + |Vin|) / 2. WORKED EXAMPLE: 60 kt outbound next to 40 kt inbound "
                    "gives Vrot = 50 kt, a tornadic vortex signature.\n\n"
                    "PITFALLS: velocity is not wind (a storm moving across the beam shows zero), and reflectivity colors "
                    "(red = heavy rain) have nothing to do with velocity colors (red = outbound)."
                ),
                "infographic": "velocity_patterns",
            },
        ],
        "word_bank": [
            ("Doppler shift", "The frequency change from targets moving toward or away from the radar."),
            ("NEXRAD / WSR-88D", "The U.S. network of about 160 S-band Doppler weather radars."),
            ("Reflectivity", "How much power returns to the radar; shown in dBZ."),
            ("dBZ", "The logarithmic reflectivity scale: +10 dBZ is 10 times the power."),
            ("Composite reflectivity", "The highest reflectivity in the whole column above each point."),
            ("VIL", "Vertically integrated liquid: estimated water in the column; high means large hail."),
            ("Volume coverage pattern", "The set of tilt angles the radar runs."),
            ("Cone of silence", "The unscanned region directly above the radar."),
            ("Anomalous propagation", "False ground echoes from a beam bent down by an inversion."),
            ("Bright band", "A ring of strong echo where snow melts."),
            ("Aliasing", "A velocity beyond the Nyquist limit wrapping around to the opposite sign."),
            ("Couplet", "Inbound and outbound velocity side by side, showing rotation."),
            ("Mesocyclone / TVS", "A broad rotating updraft / a tight, intense rotation signature."),
            ("Storm-relative motion", "Velocity with the storm's own motion removed."),
        ],
        "key_facts": [
            "NEXRAD: ~160 WSR-88D, S-band (10 cm), pulse transmits ~7 s per hour; TDWR is C-band (5 cm) at ~45 airports.",
            "dBZ = 10 log10 Z; +10 dBZ = 10x power, +3 dBZ ~ 2x. Z is the sum of D^6, so size dominates. 60+ dBZ usually means hail.",
            "Base = one tilt; composite = max in the column (shows hail aloft, hides the hook); VIL high = large hail.",
            "Beam height (0.5 deg): ~1.5 km at 100 km, ~2.6 km at 150 km, ~4 km at 200 km. Far storms are overshot.",
            "AP, ground clutter, bright band, range folding, aliasing, three-body spike, beam blockage.",
            "Velocity: green = inbound, red = outbound; cross-beam motion reads zero. Cyclonic couplet: inbound left, outbound right.",
            "Vrot = (Vout + Vin) / 2. TVS = tight couplet in adjacent gates. Use SRM for rotation.",
        ],
        "quick_check": [
            ("Core A is 55 dBZ and core B is 35 dBZ. How much more power does A return?", "20 dB difference = 10^2 = 100 times."),
            ("Why can't a radar 200 km away see a tornado circulation?", "The 0.5 degree beam is about 4 km up there, far above the lowest kilometer."),
            ("A storm moving straight across the radar beam shows what velocity?", "About zero, because only the part toward or away from the radar is measured."),
            ("Green SW of the radar and red NE of it. What is the wind direction?", "From the southwest."),
            ("60 kt outbound next to 30 kt inbound: what is Vrot?", "(60 + 30) / 2 = 45 kt."),
        ],
        "cards": [
            {
                "term": "dBZ",
                "badge": ("dBZ", "log scale", RED),
                "analogy": "A volume dial where each +10 notch is ten times louder.",
                "explanation": "dBZ = 10 log10(Z), with Z the sum of drop diameter to the sixth power. +10 dBZ is 10 times more power; 60+ dBZ usually means hail.",
                "why": "Radar color questions and 'how many times stronger' math use it.",
            },
            {
                "term": "Composite reflectivity",
                "badge": ("COMP", "max in column", WARM),
                "analogy": "Looking down through a skyscraper and showing only the brightest floor.",
                "explanation": "The highest reflectivity anywhere in the vertical column. It shows hail cores aloft but hides low-level features such as the hook or a BWER.",
                "why": "Choosing base or composite is a common product question.",
            },
            {
                "term": "Beam height",
                "badge": ("OVERSHOOT", "far away", COLD),
                "analogy": "A flashlight beam going straight while the ground curves away.",
                "explanation": "The 0.5 degree beam is about 1.5 km up at 100 km and 4 km up at 200 km, so low-level storm features far from the radar are missed.",
                "why": "It explains why distant tornadoes and snow can be invisible.",
            },
            {
                "term": "Doppler velocity",
                "badge": ("V", "toward / away", GREEN),
                "analogy": "A train horn that sounds higher as it comes toward you.",
                "explanation": "Radial velocity: green inbound, red outbound. Only the part of the motion along the beam is seen; cross-beam motion reads zero.",
                "why": "It is how forecasters spot rotation and measure damaging winds.",
            },
            {
                "term": "Couplet / TVS",
                "badge": ("TVS", "tight couplet", PURPLE),
                "analogy": "Two neighboring pixels pulling in opposite directions.",
                "explanation": "Inbound and outbound winds side by side show rotation. A mesocyclone is a broad couplet (2-10 km); a TVS is a tight couplet with gate-to-gate shear. Vrot = (Vout + Vin) / 2.",
                "why": "It is the most important tornado-warning clue on velocity.",
            },
            {
                "term": "Anomalous propagation",
                "badge": ("AP", "false echo", ICE),
                "analogy": "A flashlight beam bent down into the floor.",
                "explanation": "A super-refracted beam (under an inversion) hits the ground, producing speckled, stationary, near-zero-velocity echoes, mostly at night.",
                "why": "Recognizing artifacts keeps you from mistaking them for storms.",
            },
        ],
    },
    # ------------------------------------------------------------------ 7
    {
        "unit": 2,
        "name": "Meteorology: Dual-Polarization & Radar Signatures",
        "description": "ZDR, correlation coefficient and KDP; telling rain, hail, snow and debris apart; and the severe-storm signatures: hook echo, inflow notch, BWER, hail spike, V-notch, debris ball and TDS.",
        "goals": [
            "Explain what dual-polarization adds to radar.",
            "Use ZDR, CC and KDP to tell rain, hail, snow and debris apart.",
            "Recognize hook, notch, BWER, hail spike, V-notch and debris signatures.",
        ],
        "sections": [
            {
                "heading": "Two pulses are better than one",
                "body": (
                    "Since the 2011-2013 upgrade, every WSR-88D sends pulses with both HORIZONTAL and VERTICAL orientation. "
                    "Comparing the returns tells size, shape and type, not just how much. Large raindrops flatten into "
                    "hamburger-bun shapes as they fall (wider than tall); tumbling hail looks round on average; debris is "
                    "irregular. Benefits: better rain estimates, telling heavy rain from hail, locating the rain-snow line "
                    "and confirming tornado debris.\n\n"
                    "• DIFFERENTIAL REFLECTIVITY (ZDR), in dB: horizontal versus vertical return. Positive means wider than "
                    "tall. Rain is about +0.5 to +4 dB (higher for big drops). Hail is near 0 even with very high "
                    "reflectivity. Dry snow is near 0.\n"
                    "• CORRELATION COEFFICIENT (CC), 0 to 1: how alike the targets in a volume are. Rain and dry snow are "
                    "above about 0.97. Hail is about 0.80-0.95. Debris, birds and insects are below about 0.8, often below "
                    "0.7.\n"
                    "• SPECIFIC DIFFERENTIAL PHASE (KDP), degrees per km: the phase delay as the pulse passes through liquid "
                    "water. High in heavy rain (often 1-5), the best rain-rate estimator; near 0 for dry hail and snow.\n"
                    "• HYDROMETEOR CLASSIFICATION: an algorithm that combines everything and labels rain, hail, snow, "
                    "biological targets and ground clutter.\n\n"
                    "MEMORIZE:\n"
                    "• HAIL: high reflectivity + ZDR near 0 + lowered CC.\n"
                    "• VERY HEAVY RAIN: high reflectivity + high ZDR + CC near 1 + high KDP.\n"
                    "• DEBRIS: CC below about 0.8 under a velocity couplet.\n"
                    "• In winter, a ring of lowered CC and raised ZDR marks the MELTING LAYER, where snow turns to rain."
                ),
                "infographic": "dualpol_table",
            },
            {
                "heading": "Signatures of severe storms",
                "body": (
                    "• HOOK ECHO (reflectivity): a hook-shaped appendage on the right-rear (usually southwest) flank of a "
                    "supercell. Rain wraps around the mesocyclone; a tornado is possible near the tip.\n"
                    "• INFLOW NOTCH (reflectivity): a notch of weak echo on the inflow side of the storm; strong inflow of "
                    "warm, moist air.\n"
                    "• WEAK ECHO REGION (WER) and BOUNDED WEAK ECHO REGION (BWER): low reflectivity under an overhang of "
                    "high reflectivity, enclosed on the sides and top in a BWER. An updraft so strong that precipitation "
                    "can't form or fall inside it; hail grows in the curtain around it. Seen best in cross-sections or by "
                    "comparing tilts.\n"
                    "• THREE-BODY SCATTER SPIKE (hail spike): a weak spike pointing straight away from the radar behind a "
                    "60+ dBZ core. Microwaves bounce from large hail to the ground, back to the hail, then to the radar, "
                    "so they arrive late and are placed farther out. It almost always means large hail.\n"
                    "• V-NOTCH: a V-shaped gap on the downwind edge of a storm, where very strong upper winds flow around an "
                    "intense updraft like water around a rock.\n"
                    "• DEBRIS BALL (reflectivity): a small round high-dBZ spot at the hook tip, lofted debris.\n"
                    "• MESOCYCLONE and TVS (velocity): broad and tight couplets.\n"
                    "• TORNADO DEBRIS SIGNATURE (TDS): a small area of very low CC at the couplet with ZDR near 0: a tornado "
                    "on the ground causing damage.\n"
                    "• BOW ECHO and REAR-INFLOW NOTCH: damaging straight-line winds.\n"
                    "• FINE LINE: a thin line of weak echo ahead of storms, a gust front, outflow boundary or dryline, where "
                    "insects and dust collect.\n"
                    "• HAIL CORE: 60+ dBZ with ZDR near 0 and lowered CC, best seen on composite reflectivity.\n\n"
                    "A radar operator decides whether a storm is severe from a combination: high dBZ and VIL, high echo "
                    "tops, strong low-level velocities, and signatures such as a hook, BWER, hail spike, bow echo or couplet."
                ),
                "infographic": "radar_signatures",
            },
        ],
        "word_bank": [
            ("Dual-polarization", "Radar that sends horizontal and vertical pulses to learn target size and shape."),
            ("ZDR", "Differential reflectivity: horizontal minus vertical return; positive for flat drops."),
            ("Correlation coefficient (CC)", "How alike the targets are; low values mean mixed or irregular targets such as debris."),
            ("KDP", "Specific differential phase: high in heavy rain; the best rain-rate tool."),
            ("Hook echo", "A hook on a supercell's right-rear flank; rain wrapped around a mesocyclone."),
            ("Inflow notch", "A notch of weak echo showing strong inflow."),
            ("BWER", "Bounded weak echo region: a vault under an overhang; a very strong updraft."),
            ("Three-body scatter spike", "A weak spike behind a hail core that points away from the radar."),
            ("V-notch", "A V-shaped gap on a storm's downwind edge; a strong storm."),
            ("Debris ball", "A small round high-reflectivity spot at the hook tip."),
            ("Tornado debris signature", "A pocket of very low CC at the couplet: debris in the air."),
            ("Fine line", "A thin line of weak echo marking a gust front or dryline."),
        ],
        "key_facts": [
            "Hail: Z 60+, ZDR ~0, CC 0.80-0.95.  Heavy rain: high Z, high ZDR, CC > 0.97, high KDP.",
            "Debris: CC below ~0.8 (often < 0.7) under a couplet = TDS. Birds and insects: CC below ~0.7, ZDR high and noisy.",
            "Dry snow: CC > 0.97, ZDR ~0. Melting layer: ring of low CC and high ZDR.",
            "Hook echo on the right-rear (southwest) flank; debris ball at its tip; inflow notch on the inflow side.",
            "BWER: strongest updraft; hail grows around it. Three-body spike = large hail.",
            "V-notch = strong upper winds around an intense updraft. Bow echo = damaging straight-line winds.",
            "Fine line = outflow boundary, gust front or dryline.",
        ],
        "quick_check": [
            ("ZDR near 0, Z at 62 dBZ, CC 0.88. What is the target?", "Hail."),
            ("CC drops to 0.6 in a small spot under a tight velocity couplet. What is it?", "A tornado debris signature: a tornado on the ground."),
            ("What does a three-body spike tell you?", "Large hail in the core ahead of the spike."),
            ("Which flank of a supercell usually has the hook?", "The right-rear (southwest) flank."),
            ("What does a BWER indicate?", "An extremely strong updraft, with hail growing around its edge."),
        ],
        "cards": [
            {
                "term": "ZDR",
                "badge": ("ZDR", "flat or round", BLUE),
                "analogy": "Are the targets pancakes (positive) or balls (zero)?",
                "explanation": "Differential reflectivity compares horizontal and vertical returns. Big raindrops flatten and read positive (+0.5 to +4 dB); tumbling hail and debris read near 0.",
                "why": "It tells rain from hail.",
            },
            {
                "term": "Correlation coefficient",
                "badge": ("CC", "how alike", GREEN),
                "analogy": "A class photo: everyone identical (1.0) or a jumbled crowd (low).",
                "explanation": "Near 1 for uniform rain and dry snow; 0.80-0.95 for hail; below about 0.8 for debris, birds and insects.",
                "why": "A drop of CC under a couplet confirms a tornado debris signature.",
            },
            {
                "term": "KDP",
                "badge": ("KDP", "rain rate", COLD),
                "analogy": "How much a pulse is slowed by wading through water.",
                "explanation": "Specific differential phase, in degrees per km. High (1-5) in heavy rain; near 0 for dry hail and snow. The best radar rain-rate estimator.",
                "why": "It separates heavy rain from hail.",
            },
            {
                "term": "Hook echo",
                "badge": ("HOOK", "right-rear", RED),
                "analogy": "Rain curling around a spinning pole.",
                "explanation": "A hook-shaped appendage on the southwest flank of a supercell; rain wraps around the mesocyclone. A tornado is possible near the tip, where a debris ball may show.",
                "why": "The classic tornado reflectivity signature, visible only close to the radar.",
            },
            {
                "term": "BWER",
                "badge": ("BWER", "updraft vault", PURPLE),
                "analogy": "A tunnel so fast that raindrops can't form inside it.",
                "explanation": "A bounded weak echo region: low reflectivity under an overhang, enclosed on the sides and top. The updraft is so strong that precipitation can't form or fall inside; hail grows around it.",
                "why": "It marks the strongest updraft in a severe storm.",
            },
            {
                "term": "Three-body scatter spike",
                "badge": ("SPIKE", "large hail", WARM),
                "analogy": "A pinball bouncing off a hailstone and the ground before reaching you.",
                "explanation": "A weak spike pointing away from the radar behind a 60+ dBZ core: radar energy scatters from hail to the ground and back, arriving late.",
                "why": "A trusted large-hail clue.",
            },
        ],
    },
    # ------------------------------------------------------------------ 8
    {
        "unit": 2,
        "name": "Meteorology: Satellite Imagery",
        "description": "Geostationary vs. polar orbits, GOES, the visible, infrared and water-vapor channels, enhanced-V and overshooting tops, MCCs, and the research satellites on tests (MODIS, CERES, CloudSat, CALIPSO).",
        "goals": [
            "Compare geostationary and polar-orbiting satellites.",
            "Say what visible, infrared and water-vapor imagery show and when each works.",
            "Recognize storm features in satellite images.",
            "Match research satellites to what they measure.",
        ],
        "sections": [
            {
                "heading": "Two kinds of orbit",
                "body": (
                    "Weather satellites carry PASSIVE radiometers that measure radiation in chosen wavelength bands "
                    "(channels).\n\n"
                    "• GEOSTATIONARY (GEO): about 35,786 km above the equator, circling once a day so it hovers over one "
                    "spot. GOES (Geostationary Operational Environmental Satellite): GOES-East near 75 W (GOES-19 since April 2025) and GOES-West near "
                    "137 W (GOES-18). It sees the same hemisphere all the time: the full disk every 10 minutes, the continental U.S. "
                    "every 5 minutes, and 1-minute sectors over storms. Weakness: coarser detail and a poor view poleward of "
                    "about 60-70 degrees.\n"
                    "• POLAR-ORBITING (LEO): about 800-850 km up, passing nearly over both poles, about 14 orbits a day, "
                    "crossing each latitude at the same local time. It covers the whole globe twice a day with finer detail, "
                    "but can't loop a developing storm. Examples: JPSS (NOAA-20, NOAA-21, Suomi NPP), NASA's Terra and Aqua.\n\n"
                    "HISTORY: TIROS-1 (1960) was the first weather satellite; GOES-1 (1975) the first GOES. The current "
                    "GOES-R series (GOES-16 to GOES-19) carries the ADVANCED BASELINE IMAGER (ABI, 16 channels) and the "
                    "GEOSTATIONARY LIGHTNING MAPPER (GLM), which maps total lightning day and night. Rapidly rising flash "
                    "rates often come before severe weather."
                ),
            },
            {
                "heading": "The three main channels",
                "body": (
                    "• VISIBLE (about 0.6 micrometers): reflected sunlight, like a black-and-white photo. DAYTIME ONLY. "
                    "Brightness depends on ALBEDO: thick clouds and fresh snow are bright, thin cirrus is see-through, oceans "
                    "and forests are dark. Best for texture: bubbly cumulus towers, overshooting tops, gravity waves, cloud "
                    "streets, outflow-boundary arcs, hurricane eyes, and shadows cast by tall towers at low sun. Weakness: "
                    "can't tell high from low cloud; fog and snow both look white.\n"
                    "• INFRARED (IR, about 10-12 micrometers): emitted heat, shown as a brightness temperature. Works DAY AND "
                    "NIGHT. Colder means higher, and by convention cold is white. Used for cloud-top height and intensity. "
                    "Weakness: low cloud and fog are nearly as warm as the ground, so they are hard to see, especially at night.\n"
                    "• WATER VAPOR (WV, about 6-7 micrometers): wavelengths water vapor itself absorbs and re-emits, so the "
                    "satellite sees the top of the moist layer in the middle and upper troposphere even with no cloud. Moist "
                    "air looks white; dry air is dark. WV shows jet streams, troughs, upper lows, dry slots and atmospheric "
                    "rivers. It doesn't see the surface.\n\n"
                    "ENHANCED IR paints only the coldest tops in bright colors, so the tallest storms jump out. Other bands: "
                    "shortwave IR (3.9 micrometers) shows night fog and fire hot spots; near-IR (1.6) separates snow from "
                    "cloud. Microwave sensors on polar orbiters see through cloud to rain bands.\n\n"
                    "PHYSICS: Wien's law says peak wavelength = 2898 micrometer-K / T. Earth and clouds (200-300 K) peak near "
                    "10-14 micrometers (the IR window); the Sun (about 5,800 K) peaks near 0.5 (visible).\n\n"
                    "PITFALL: white on IR means cold, not necessarily thick (thin cirrus can be as white as a storm), and "
                    "bright on visible doesn't mean high (thick low stratus is bright). A storm that is bright on visible AND "
                    "cold on IR is deep. At night, only IR and WV are available."
                ),
                "infographic": "satellite_channels",
            },
            {
                "heading": "Storm features from space",
                "body": (
                    "• DEVELOPING THUNDERSTORM: on a visible loop, cumulus towers growing, then a smooth anvil spreading "
                    "downwind.\n"
                    "• OVERSHOOTING TOP: a dome rising above the flat anvil (and a small cold spot on IR); a very strong "
                    "updraft piercing the tropopause.\n"
                    "• ENHANCED-V or COLD-U: a V- or U-shaped band of cold tops opening downwind of an overshooting top, with "
                    "a warm spot inside; strongly linked to severe hail, wind and tornadoes.\n"
                    "• MESOSCALE CONVECTIVE COMPLEX (MCC): a huge, roughly circular cold shield (cloud tops colder than about "
                    "-32 C over more than 100,000 km2, with a colder -52 C core over 50,000 km2, lasting 6 hours or more), "
                    "usually forming at night over the Plains. MCCs are identified by satellite, not radar.\n"
                    "• SQUALL LINE: a long line of cold tops with a sharp leading edge.\n"
                    "• MIDLATITUDE CYCLONE: a comma cloud with a DRY SLOT (dark on WV, cloud-free on visible) wrapping into "
                    "the center behind the cold front.\n"
                    "• HURRICANE: spiral bands around a central dense overcast and, when mature, a clear warm eye.\n"
                    "• CLOUD STREETS: parallel rows of cumulus along the wind; cold air over warm lakes before lake-effect "
                    "snow.\n"
                    "• ARC CLOUD: a curved line of cumulus marking an outflow boundary; new storms often fire where it meets "
                    "other boundaries."
                ),
            },
            {
                "heading": "Research satellites on tests",
                "body": (
                    "• MODIS (on NASA's Terra, 1999, morning pass, and Aqua, 2002, afternoon pass): a passive imager with 36 "
                    "bands; clouds, aerosols and smoke, fires, snow and ice, sea-surface temperature, vegetation. Not a GOES "
                    "instrument.\n"
                    "• CERES: passive broadband radiometer for Earth's radiation budget.\n"
                    "• CLOUDSAT: an active 94 GHz cloud-profiling radar; vertical cross-sections of clouds, even in "
                    "hurricanes.\n"
                    "• CALIPSO: an active lidar; thin clouds and aerosols (dust, smoke).\n"
                    "• AURA: ozone, air quality and trace gases.\n"
                    "• The A-TRAIN: satellites (Aqua, Aura, CloudSat, CALIPSO) flying in close formation so the same scene is "
                    "measured minutes apart.\n\n"
                    "Active sensors (radar, lidar, SAR) see through cloud cover that blocks visible and IR sensors."
                ),
            },
        ],
        "word_bank": [
            ("Geostationary", "An orbit 35,786 km up over the equator that stays over one spot."),
            ("Polar-orbiting", "A low orbit passing over both poles, covering the whole Earth twice a day."),
            ("GOES", "The U.S. Geostationary Operational Environmental Satellite series."),
            ("ABI / GLM", "GOES-R's 16-channel imager / its lightning mapper."),
            ("Albedo", "How much sunlight a surface reflects."),
            ("Brightness temperature", "The temperature a satellite infers from infrared radiation."),
            ("Water vapor channel", "A channel that sees moisture in the middle and upper air."),
            ("Overshooting top", "A dome poking above an anvil: a very strong updraft."),
            ("Enhanced-V", "A V-shaped cold pattern downwind of an overshooting top; severe storm clue."),
            ("MCC", "Mesoscale convective complex: a huge circular cold-cloud shield seen from space."),
            ("Dry slot", "A cloud-free wedge of dry air wrapping into a cyclone."),
            ("MODIS", "A 36-band imager on Terra and Aqua."),
        ],
        "key_facts": [
            "GEO 35,786 km over the equator (GOES: full disk 10 min, U.S. 5 min, 1 min sectors). Polar ~800-850 km, ~14 orbits/day.",
            "Visible: reflected light, daytime only, bright = thick. IR: temperature, day and night, white = cold = high. WV: mid/upper moisture, white = moist.",
            "Overshooting top, enhanced-V and cold-U = severe storm clues. MCC: -32 C shield over 100,000 km2, 6+ hours.",
            "Dry slot: dark on WV, clear on visible, wraps behind the cold front.",
            "MODIS (Terra, Aqua), CERES (radiation budget), CloudSat (active radar), CALIPSO (active lidar), A-Train.",
            "TIROS-1 1960, GOES-1 1975. GLM maps total lightning day and night.",
        ],
        "quick_check": [
            ("Which channel works at night and shows cold, high cloud tops?", "Infrared."),
            ("Which channel shows moisture in clear air?", "Water vapor."),
            ("What does an overshooting top mean?", "A very strong updraft pushing through the tropopause."),
            ("Why do polar-orbiting satellites give finer detail than GOES?", "They are about 45 times closer to Earth."),
            ("Which satellite carries an active cloud-profiling radar?", "CloudSat."),
        ],
        "cards": [
            {
                "term": "Geostationary vs. polar",
                "badge": ("GEO/LEO", "orbits", PURPLE),
                "analogy": "A security camera on a pole versus a patrol car.",
                "explanation": "Geostationary (35,786 km) hovers over one spot and can loop storms; polar-orbiting (800-850 km) covers the globe twice daily in finer detail but can't loop.",
                "why": "A very common comparison question.",
            },
            {
                "term": "Visible imagery",
                "badge": ("VIS", "daytime", GOLD),
                "analogy": "A black-and-white photo taken in sunlight.",
                "explanation": "Reflected sunlight; bright means thick cloud or snow. Best for texture, shadows and boundaries. Useless at night.",
                "why": "It gives the best look at cumulus towers and overshooting tops.",
            },
            {
                "term": "Infrared imagery",
                "badge": ("IR", "cold = high", RED),
                "analogy": "A thermometer for cloud tops.",
                "explanation": "Emitted heat as a temperature; colder tops are higher. Works day and night; enhanced IR colors the coldest tops.",
                "why": "It is how storm intensity is judged from space.",
            },
            {
                "term": "Water vapor imagery",
                "badge": ("WV", "moisture", ICE),
                "analogy": "X-ray vision for moisture in the sky.",
                "explanation": "Senses 6-7 micrometer radiation absorbed by water vapor, so it shows mid and upper-level moisture even without cloud. Moist = white, dry = dark.",
                "why": "It reveals jets, troughs, dry slots and atmospheric rivers.",
            },
            {
                "term": "Enhanced-V",
                "badge": ("V", "severe clue", WARM),
                "analogy": "Wind-swept cold wings behind a storm's peak.",
                "explanation": "A V-shaped band of cold cloud tops opening downwind of an overshooting top with a warm spot inside; associated with severe hail, wind and tornadoes.",
                "why": "A satellite-only way to flag a severe storm.",
            },
            {
                "term": "MODIS",
                "badge": ("MODIS", "36 bands", GREEN),
                "analogy": "A 36-color camera on two NASA satellites.",
                "explanation": "A passive imager on Terra (morning pass) and Aqua (afternoon) measuring clouds, aerosols, fires, snow, sea ice, sea-surface temperature and vegetation.",
                "why": "Not a GOES instrument: a classic distractor.",
            },
        ],
    },
    # ------------------------------------------------------------------ 9
    {
        "unit": 2,
        "name": "Meteorology: Surface Maps, Station Models & METAR",
        "description": "Isolines, front symbols, decoding the station model (pressure code, wind barbs, sky cover, weather symbols), decoding METARs, and reading meteograms.",
        "goals": [
            "Name the isolines and say what each connects.",
            "Identify front symbols and read isobar spacing for wind strength.",
            "Decode a station model, including the pressure code and wind barbs.",
            "Decode a METAR, including the weather codes, ceiling and remarks.",
            "Read a meteogram for fronts and thunderstorm passage.",
        ],
        "sections": [
            {
                "heading": "Isolines and front symbols",
                "body": (
                    "Weather maps join points of equal value with isolines:\n\n"
                    "• ISOBAR: pressure (sea level on surface maps), usually every 4 hPa.\n"
                    "• ISOTHERM: temperature; packed isotherms mark fronts.\n"
                    "• ISODROSOTHERM: dew point; packed lines mark a dryline.\n"
                    "• ISOHYET: precipitation amount.\n"
                    "• ISOTACH: wind speed (upper-air charts, jet streaks).\n"
                    "• ISALLOBAR: pressure change over a time (falls ahead of an approaching low).\n"
                    "• HEIGHT CONTOUR (ISOHYPSE): height of a pressure surface on upper-air charts (850, 500, 300 hPa).\n\n"
                    "Close isobars mean a steep gradient and strong wind. WORKED EXAMPLE: at A the 1000 and 1004 hPa isobars "
                    "are 200 km apart (2 hPa per 100 km); at B the 1012 and 1016 isobars are 50 km apart (8 hPa per 100 km). "
                    "B has four times the gradient and much stronger wind, even though A has lower pressure.\n\n"
                    "FRONT SYMBOLS (symbols sit on the side the front moves toward):\n"
                    "• COLD FRONT: blue line with triangles.\n"
                    "• WARM FRONT: red line with half circles.\n"
                    "• STATIONARY FRONT: alternating blue triangles and red half circles on opposite sides.\n"
                    "• OCCLUDED FRONT: purple line with triangles and half circles on the same side.\n"
                    "• TROUGH: dashed orange/brown line. SQUALL LINE: red dash-dot-dot line.\n"
                    "• DRYLINE: orange/brown line with open half circles (scallops).\n\n"
                    "On a severe-weather map, look for the boundaries where storms start: fronts, drylines, outflow boundaries "
                    "and the TRIPLE POINT where a dryline meets a front. On an 850 hPa chart, wind blowing from warm isotherms "
                    "toward a point means warm advection there."
                ),
            },
            {
                "heading": "The station model",
                "body": (
                    "A station model packs one observation into one symbol around a circle at the station. In the U.S. "
                    "version, temperatures are in F, wind in knots and pressure in coded tenths of hPa.\n\n"
                    "• UPPER LEFT: air temperature. LOWER LEFT: dew point (the gap is the dew-point depression).\n"
                    "• LEFT, between them: present-weather symbol (dots = rain, asterisks = snow, commas = drizzle, a triangle "
                    "= hail or sleet, three lines = fog, infinity = haze, a lightning-R = thunderstorm).\n"
                    "• CENTER CIRCLE: sky cover in eighths (oktas): empty = clear, half-filled = 4/8, solid = 8/8 overcast, "
                    "an X = sky obscured (fog, heavy snow). Calm is a second circle around the first.\n"
                    "• SHAFT: points toward where the wind comes FROM. BARBS: half barb 5 kt, full barb 10, flag (pennant) "
                    "50. WORKED EXAMPLE: one flag, one full barb and one half barb = 50 + 10 + 5 = 65 kt. 1 kt = 1.15 mph.\n"
                    "• UPPER RIGHT: sea-level pressure code: the last three digits in tenths of hPa. If the code is under 500, "
                    "put 10 in front: 147 becomes 1014.7 hPa; 038 becomes 1003.8. If it is 500 or more, put 9 in front: 876 "
                    "becomes 987.6; 995 becomes 999.5. To encode, drop the leading 9 or 10 and the decimal: 1008.4 hPa is 084.\n"
                    "• RIGHT: pressure tendency: the 3-hour change in tenths of hPa, with a trace symbol. +28 means a rise of "
                    "2.8 hPa.\n"
                    "• LOWER RIGHT: past weather and precipitation amount.\n\n"
                    "WORKED EXAMPLE: temperature 34 F, dew point 32 F (nearly saturated), two stars (continuous light snow), "
                    "wind from the northwest at 20 kt, pressure 147 (1014.7 hPa) with +28 (rising 2.8 hPa in 3 hours), solid "
                    "circle. Story: cold northwest wind, rising pressure and snow = behind a cold front."
                ),
                "infographic": "station_model",
            },
            {
                "heading": "METAR",
                "body": (
                    "A METAR is the coded hourly surface observation made at airports, mostly by ASOS. A SPECI is a special "
                    "report between hours when conditions change significantly. Groups always come in the same order: "
                    "type, station, day and time, wind, visibility, runway visual range, present weather, sky condition, "
                    "temperature/dew point, altimeter, then remarks after RMK.\n\n"
                    "• STATION: four letters (K plus three for the contiguous U.S., such as KOKC).\n"
                    "• TIME: 122253Z = the 12th at 2253 UTC. Z means Zulu = UTC, NOT local time.\n"
                    "• WIND: 27035G52KT = from 270 degrees (true) at 35 kt, gusting to 52. VRB04KT = variable. 00000KT = calm.\n"
                    "• VISIBILITY: statute miles (10SM, 1/2SM, M1/4SM = less than 1/4).\n"
                    "• WEATHER: - light, none moderate, + heavy; TS thunderstorm, SH showers, FZ freezing, BL blowing; RA rain, "
                    "DZ drizzle, SN snow, GR hail, GS small hail or graupel, PL ice pellets (sleet), BR mist, FG fog, HZ haze, "
                    "FC funnel cloud, +FC tornado or waterspout, VC vicinity.\n"
                    "• SKY: FEW (1-2 eighths), SCT (3-4), BKN (5-7), OVC (8), followed by height in HUNDREDS of feet AGL: "
                    "BKN015 = 1,500 ft. CB and TCU are the only cloud types coded. VV002 = sky obscured, vertical visibility "
                    "200 ft. The CEILING is the lowest BKN, OVC or VV layer; FEW and SCT are never a ceiling.\n"
                    "• TEMPERATURE/DEW POINT: 21/18 in C; M means minus (M06 = -6 C).\n"
                    "• ALTIMETER: A2968 = 29.68 inHg. (Q1011 is the international form in hPa.)\n"
                    "• REMARKS: AO2 = station with a precipitation discriminator; PK WND 27058/2241 = peak wind 58 kt from "
                    "270 at 2241 UTC; SLP134 = sea-level pressure 1013.4 hPa (same 9-or-10 rule); T02220183 = exactly 22.2 C "
                    "and 18.3 C (first digit 0 = positive, 1 = negative); P0012 = 0.12 in of rain in the hour; RAB36 = rain "
                    "began at :36; PRESRR = pressure rising rapidly; WSHFT 30 FROPA = wind shift at :30 from a frontal "
                    "passage.\n\n"
                    "WORKED EXAMPLE: KJFK 301651Z 22018G28KT 10SM -RA BKN020 OVC070 12/09 A2992 RMK AO2 SLP134. New York JFK, "
                    "the 30th at 1651 UTC; wind from the southwest at 18 kt gusting 28; visibility 10 miles in light rain; "
                    "broken clouds at 2,000 ft (the ceiling) and overcast at 7,000; temperature 12 C, dew point 9 C; altimeter "
                    "29.92 inHg; sea-level pressure 1013.4 hPa.\n\n"
                    "SEVERE EXAMPLE: KOKC 122253Z 27035G52KT 2SM +TSRAGR BKN015CB OVC040 21/18 A2968 RMK AO2 PK WND "
                    "27058/2241: a thunderstorm with heavy rain and hail, ceiling 1,500 ft, and a 58 kt peak wind (about 67 "
                    "mph), which is above the 58 mph severe threshold.\n\n"
                    "TRAPS: times are UTC; cloud heights are in hundreds of feet; temperature below zero uses M; the altimeter "
                    "is not the sea-level pressure; a ceiling must be BKN, OVC or VV."
                ),
            },
            {
                "heading": "Meteograms and data files",
                "body": (
                    "A METEOGRAM is a time series of several variables at one place, observed (from hourly METARs) or forecast "
                    "(from a model). Learn to spot events:\n\n"
                    "• COLD FRONT: sharp drop in temperature and dew point, wind shift from south or southwest to northwest, a "
                    "pressure minimum followed by a rise, and a burst of precipitation.\n"
                    "• WARM FRONT: slow pressure fall, long steady precipitation, then a rise in temperature and dew point and "
                    "a wind shift to the south.\n"
                    "• THUNDERSTORM PASSAGE: a sudden pressure jump (the 'pressure dome' under the cold downdraft), a temperature "
                    "drop, a gust spike and a short burst of heavy rain.\n\n"
                    "A meteogram is the wrong tool for a vertical profile; use a sounding.\n\n"
                    "DATA-FILE CODES (Iowa Environmental Mesonet and similar): TMPF/TMPC temperature in F/C; DWPF/DWPC dew point; "
                    "RELH relative humidity; DRCT wind direction (from); SKNT wind speed in knots; GUST peak gust; PMSL "
                    "sea-level pressure in hPa; ALTI altimeter in inHg; VSBY visibility in miles; P01I precipitation in the past "
                    "hour in inches; SKYC sky cover; WTHR present weather."
                ),
            },
        ],
        "word_bank": [
            ("Isobar", "A line joining equal pressure."),
            ("Isotherm", "A line joining equal temperature."),
            ("Isodrosotherm", "A line joining equal dew point."),
            ("Isohyet", "A line joining equal precipitation amount."),
            ("Isotach", "A line joining equal wind speed."),
            ("Isallobar", "A line joining equal pressure change."),
            ("Dryline", "A boundary between moist and dry air, drawn with scallops."),
            ("Triple point", "Where a dryline meets a front; a favored storm spot."),
            ("Station model", "A compact symbol of one weather observation."),
            ("Oktas", "Eighths of sky covered by cloud."),
            ("METAR", "The coded hourly airport weather report."),
            ("SPECI", "A special METAR issued when conditions change significantly."),
            ("Ceiling", "The lowest broken or overcast layer, or the vertical visibility."),
            ("Meteogram", "A time series of several weather variables at one place."),
        ],
        "key_facts": [
            "Isobar pressure, isotherm temp, isodrosotherm dew point, isohyet precipitation, isotach wind speed, isallobar pressure change.",
            "Cold front: blue triangles. Warm: red half circles. Stationary: both on opposite sides. Occluded: both on the same side (purple). Dryline: scallops.",
            "Pressure code: under 500 add 10 and decimal (147 = 1014.7); 500+ add 9 (876 = 987.6).",
            "Wind barbs: half 5, full 10, flag 50; shaft points to where wind comes FROM. 1 kt = 1.15 mph.",
            "METAR: times UTC; clouds in hundreds of ft AGL; M = minus; FEW 1-2, SCT 3-4, BKN 5-7, OVC 8 eighths; ceiling = BKN/OVC/VV.",
            "A2992 = 29.92 inHg; SLP134 = 1013.4 hPa; T01220094 = 12.2 and 9.4 C.",
            "Cold-front meteogram: T and Td drop, wind to NW, pressure minimum then rise. Thunderstorm: pressure jump, temp drop, gust spike.",
        ],
        "quick_check": [
            ("Decode pressure code 876.", "Over 500, so put 9 in front: 987.6 hPa."),
            ("A barb shows 1 flag, 2 full barbs and 1 half barb. How fast is the wind?", "50 + 20 + 5 = 75 kt."),
            ("What is the ceiling in 'FEW020 SCT040 BKN060'?", "6,000 ft: the lowest broken layer. FEW and SCT don't count."),
            ("What does 'M04' mean in a temperature group?", "-4 C."),
            ("Station A has isobars 100 km apart and B has them 25 km apart. Where is the wind stronger?", "At B, with four times the pressure gradient."),
        ],
        "cards": [
            {
                "term": "Station model pressure code",
                "badge": ("147", "= 1014.7", GOLD),
                "analogy": "A secret code where you add the leading digits back.",
                "explanation": "Take the last three digits in tenths of hPa. Under 500: put 10 in front (147 = 1014.7). 500 or more: put 9 in front (876 = 987.6).",
                "why": "A guaranteed decoding question.",
            },
            {
                "term": "Wind barbs",
                "badge": ("5-10-50", "barbs", COLD),
                "analogy": "Feathers on an arrow: little for 5, big for 10, flag for 50.",
                "explanation": "The shaft points to where the wind comes from. Add the feathers: half barb 5 kt, full barb 10, flag 50. Calm is a double circle.",
                "why": "Appears on every map-reading test.",
            },
            {
                "term": "Isobars",
                "badge": ("ISOBAR", "close = windy", PURPLE),
                "analogy": "Contour lines on a hill: closer lines mean a steeper slope.",
                "explanation": "Lines of equal sea-level pressure, usually every 4 hPa. Close spacing means a steep gradient and strong wind.",
                "why": "Spacing, not the pressure value, tells wind strength.",
            },
            {
                "term": "METAR",
                "badge": ("METAR", "airport code", GREEN),
                "analogy": "A weather telegram with groups in a fixed order.",
                "explanation": "Type, station, UTC day and time, wind, visibility, weather, sky (height in hundreds of feet), temperature/dew point (M = minus), altimeter, then RMK remarks.",
                "why": "Decoding METARs is a standard data question.",
            },
            {
                "term": "Ceiling",
                "badge": ("CEIL", "BKN / OVC", ICE),
                "analogy": "The lowest solid roof over the airport.",
                "explanation": "The height of the lowest broken (5-7 eighths) or overcast layer, or the vertical visibility in an obscuration. FEW and SCT are never a ceiling.",
                "why": "A common METAR trap.",
            },
            {
                "term": "Dryline",
                "badge": ("DRYLINE", "scallops", WARM),
                "analogy": "A wall between juicy Gulf air and dry desert air.",
                "explanation": "A boundary between moist and dry air, common on the southern Plains, drawn with scalloped half circles. A sharp drop in dew point over a short distance.",
                "why": "A top location for Plains storms to form.",
            },
        ],
    },
    # ------------------------------------------------------------------ 10
    {
        "unit": 2,
        "name": "Meteorology: Hodographs, Meteograms & Computer Models",
        "description": "Reading hodographs (shear, veering, helicity, storm types), simple forecasting methods, and numerical weather prediction: models, ensembles, MOS and why forecasts fail.",
        "goals": [
            "Plot and read a hodograph and calculate bulk shear.",
            "Link hodograph shape to the storm type it favors.",
            "Compare persistence, trend, climatology, analog and numerical forecasting.",
            "Describe the steps of numerical weather prediction and the main models.",
            "Explain ensembles, spaghetti plots, the hurricane cone and why models disagree.",
        ],
        "sections": [
            {
                "heading": "Hodographs",
                "body": (
                    "A HODOGRAPH plots the wind at several heights as vectors from a common origin and joins their tips. It "
                    "is a picture of vertical wind shear and the quickest way to tell which storm type an environment "
                    "favors.\n\n"
                    "HOW TO PLOT: draw rings for wind speed (every 10 or 20 kt) around the origin. For each height (surface, 1 "
                    "km, 2 km, ... 6 km), draw an arrow from the origin pointing the direction the wind blows TOWARD, with "
                    "length equal to the speed. Join the tips in order of height. The segment between two points is the "
                    "shear vector for that layer.\n\n"
                    "• SPEED SHEAR: wind speed changes with height; the curve runs straight outward.\n"
                    "• DIRECTIONAL SHEAR: direction changes; the curve swings around the origin.\n"
                    "• VEERING: the wind turns clockwise with height (south at the surface, southwest at 1 km, west at 3 km). "
                    "Veering means warm-air advection in the Northern Hemisphere; BACKING (counterclockwise) means "
                    "cold-air advection.\n\n"
                    "WHAT THE SHAPE MEANS:\n"
                    "• Short and tangled (weak shear): single-cell (pulse) storms whose downdraft falls into the updraft and "
                    "kills it within an hour.\n"
                    "• Moderate shear, mostly straight: multicell clusters and lines.\n"
                    "• Long (strong shear): storms organize and the updraft stays separate from the downdraft.\n"
                    "• Straight and long: storms may split into left- and right-movers of similar strength.\n"
                    "• Curving CLOCKWISE in the lowest few kilometers: right-moving supercells, the source of most strong "
                    "tornadoes in the Northern Hemisphere.\n\n"
                    "0-6 km BULK SHEAR: below about 20 kt favors single cells; about 20-40 kt multicells and lines; 40 kt or "
                    "more allows supercells.\n\n"
                    "FORMULA: bulk shear = square root of ((u2 - u1)^2 + (v2 - v1)^2), where u is the eastward and v the "
                    "northward wind component. WORKED EXAMPLE: a 10 kt south wind at the surface is (0, 10) and a 50 kt west "
                    "wind at 6 km is (50, 0): shear = square root of 2,600 = 51 kt. The wind veers from south to west, so the "
                    "hodograph curves clockwise: a supercell environment if there is instability.\n\n"
                    "STORM-RELATIVE HELICITY (SRH) measures how much the low-level wind turns and how much of that spinning "
                    "inflow a moving storm ingests. A shear-made horizontal spin (like a rolling pencil) is tilted vertical by "
                    "an updraft, making a mesocyclone. On a hodograph it is proportional to the area swept out between the "
                    "storm-motion point and the curve. Rough guides: 0-3 km SRH above about 150 m2/s2 supports supercells "
                    "and above about 300 strong ones; 0-1 km SRH above about 100-150 favors tornadoes. Indices such as EHI "
                    "and the Significant Tornado Parameter combine instability with helicity or shear.\n\n"
                    "PITFALL: shear helps thunderstorms but HURTS hurricanes, whose warm core it tilts apart. Shear is what "
                    "makes a storm severe and organized, not one of the three basic ingredients."
                ),
                "infographic": "hodographs",
            },
            {
                "heading": "Forecasting methods",
                "body": (
                    "• PERSISTENCE: tomorrow will be like today. Best in very short range or a stagnant pattern.\n"
                    "• TREND (steady-state): systems keep their speed and direction. Best for minutes to hours: nowcasting "
                    "storms on radar, timing a front.\n"
                    "• CLIMATOLOGY: forecast the long-term average for the date. Best at long ranges, or where the climate is "
                    "very steady.\n"
                    "• ANALOG: find a past pattern that resembles today and forecast what followed. Useful in the medium range, "
                    "though no two patterns match exactly.\n"
                    "• NUMERICAL (NWP): solve the physics equations forward on a computer; the basis of nearly all modern "
                    "forecasts from hours to about two weeks.\n\n"
                    "A forecast has SKILL if it beats persistence or climatology. Forecasters blend methods."
                ),
            },
            {
                "heading": "Numerical weather prediction",
                "body": (
                    "The steps are always the same: 1) OBSERVATIONS are collected; 2) DATA ASSIMILATION blends them with the "
                    "previous short forecast (the 'first guess') into the starting analysis; 3) the model INTEGRATES the "
                    "equations forward in small time steps; 4) POST-PROCESSING turns output into maps, meteograms and "
                    "soundings. Processes too small for a grid box (individual clouds, turbulence) are represented by "
                    "approximate rules called PARAMETERIZATIONS.\n\n"
                    "• GFS (NOAA): about 13 km, 4 runs a day, 16 days. Global medium range.\n"
                    "• ECMWF ('European'): about 9 km, 4 runs a day, 10-15 days. Global; generally the highest scores.\n"
                    "• NAM: 12 km (3 km nest), 4 runs a day, 84 hours. Regional. NWS scheduled it (with SREF and HREF) for retirement on Nov 3, 2026, replaced by the RRFS, but tests still use it.\n"
                    "• RAP: about 13 km, hourly, up to about 51 hours.\n"
                    "• HRRR: 3 km, hourly, 18 hours (48 hours on the 00, 06, 12 and 18 UTC runs). A CONVECTION-ALLOWING model that simulates individual thunderstorms and "
                    "lines.\n"
                    "• Hurricane models (HAFS): moving nests for track and intensity.\n\n"
                    "GLOBAL models show large patterns days ahead; REGIONAL models run finer over a small area using a global "
                    "model's edges (boundary conditions).\n\n"
                    "ENSEMBLES run the model many times with slightly different starting conditions (GEFS about 31 members; "
                    "ECMWF about 51). Where members agree, confidence is high; the spread is itself information. The "
                    "ensemble mean is usually better than any single member after the first few days. A SPAGHETTI PLOT draws "
                    "one contour or storm track per member: tight bundle = confident; spilled spaghetti = uncertain.\n\n"
                    "MOS (model output statistics) corrects model output using past errors at each station (for example, a "
                    "model always 2 F too warm in a valley) and gives station forecasts.\n\n"
                    "HURRICANES: the official NHC track is close to a consensus of the best models. The CONE OF UNCERTAINTY "
                    "is built so about two-thirds of past track errors fall inside; the center stays in the cone only about "
                    "60-70% of the time, and the cone says NOTHING about the storm's size or impacts. Intensity is harder than "
                    "track because rapid intensification depends on small inner-core processes and ocean heat.\n\n"
                    "WHY MODELS DISAGREE AND FADE: imperfect starting data (sparse observations over oceans and aloft); CHAOS "
                    "(small errors grow until, after about two weeks, day-to-day skill is gone); different resolution and "
                    "parameterization; and numerical errors."
                ),
                "infographic": "nwp_pipeline",
            },
        ],
        "word_bank": [
            ("Hodograph", "A diagram joining the tips of wind vectors at different heights."),
            ("Wind shear", "Change of wind speed or direction with height."),
            ("Veering / backing", "Winds turning clockwise / counterclockwise with height."),
            ("Bulk shear", "The vector difference between winds at two heights."),
            ("Storm-relative helicity", "A measure of low-level spin a storm can ingest; high favors tornadoes."),
            ("Persistence forecast", "Assuming tomorrow will be like today."),
            ("NWP", "Numerical weather prediction: solving the physics on a computer."),
            ("Data assimilation", "Blending observations with the last forecast to make the starting analysis."),
            ("Parameterization", "An approximate rule for processes smaller than a model grid box."),
            ("Convection-allowing model", "A model fine enough (about 4 km) to simulate thunderstorms directly, like the HRRR."),
            ("Ensemble", "Many runs of a model from slightly different starts."),
            ("Spaghetti plot", "A map showing one contour or track from every ensemble member."),
            ("MOS", "Model output statistics: station-specific corrections to model output."),
            ("Cone of uncertainty", "The area likely to contain a hurricane's center; it says nothing about size."),
        ],
        "key_facts": [
            "Hodograph arrows point where the wind blows TOWARD. Veering = clockwise = warm advection; backing = cold advection.",
            "0-6 km bulk shear: under 20 kt single cell; 20-40 multicell/lines; 40+ kt supercells. Clockwise curve = right-moving supercells.",
            "Bulk shear = sqrt((u2-u1)^2 + (v2-v1)^2).  SRH 0-1 km > 100-150 m2/s2 favors tornadoes.",
            "Shear helps thunderstorms but hurts hurricanes.",
            "NWP steps: observe, assimilate, integrate, post-process. Skill fades after ~2 weeks (chaos).",
            "GFS ~13 km 16 d; ECMWF ~9 km; NAM 12/3 km 84 h; RAP hourly; HRRR 3 km hourly 18 h (convection-allowing).",
            "Ensemble spread = uncertainty. The hurricane cone shows track uncertainty, not size of impacts.",
        ],
        "quick_check": [
            ("Surface wind 20 kt from the south, 6 km wind 40 kt from the west. What is the bulk shear?", "(0,20) to (40,0): sqrt(40^2 + 20^2) = about 45 kt."),
            ("What hodograph shape favors right-moving supercells?", "One that curves clockwise in the lowest few kilometers."),
            ("Which forecasting method fits a stalled high in a dry desert?", "Persistence."),
            ("Why is the HRRR good for thunderstorms?", "At 3 km it is convection-allowing: it simulates individual storms rather than parameterizing them."),
            ("Does the hurricane cone show where the wind will be strong?", "No. It shows uncertainty in the center's track, not the size or impacts."),
        ],
        "cards": [
            {
                "term": "Hodograph",
                "badge": ("HODO", "wind curve", RED),
                "analogy": "A snail trail drawn by the wind as you climb through the atmosphere.",
                "explanation": "Wind vectors at each height drawn from one origin, tips joined. A long curve is strong shear; a clockwise curve favors right-moving supercells.",
                "why": "It tells you the storm type in one glance.",
            },
            {
                "term": "Bulk shear",
                "badge": ("SHEAR", "40 kt = super", COLD),
                "analogy": "How fast the wind pulls the top of a storm away from the bottom.",
                "explanation": "The vector difference between winds at two heights: sqrt((u2-u1)^2 + (v2-v1)^2). 0-6 km shear of 40 kt or more allows supercells.",
                "why": "A calculator question on most tests.",
            },
            {
                "term": "Storm-relative helicity",
                "badge": ("SRH", "spin supply", PURPLE),
                "analogy": "How much spinning air a storm can swallow.",
                "explanation": "Measures low-level turning of wind relative to the storm. 0-1 km SRH above about 100-150 m2/s2 favors tornadoes.",
                "why": "It is the key ingredient for tornadic supercells.",
            },
            {
                "term": "Ensemble forecast",
                "badge": ("ENS", "many runs", GREEN),
                "analogy": "Asking 50 forecasters instead of one.",
                "explanation": "Many model runs from slightly different starts. Agreement means confidence; spread means uncertainty. A spaghetti plot shows one contour or track per member.",
                "why": "It is how forecasters give probabilities.",
            },
            {
                "term": "HRRR",
                "badge": ("HRRR", "3 km hourly", WARM),
                "analogy": "A magnifying glass for thunderstorms.",
                "explanation": "The High-Resolution Rapid Refresh: 3 km grid, hourly, 18 hours. Convection-allowing, so it shows storm mode.",
                "why": "The model to use for the next few hours of storms.",
            },
            {
                "term": "Cone of uncertainty",
                "badge": ("CONE", "track only", ICE),
                "analogy": "A circle of 'maybe' around the storm's center, not around its winds.",
                "explanation": "Drawn so about two-thirds of past track errors fall inside; the center stays in it only about 60-70% of the time. It says nothing about size or impacts.",
                "why": "The most misunderstood hurricane graphic.",
            },
        ],
    },
]
