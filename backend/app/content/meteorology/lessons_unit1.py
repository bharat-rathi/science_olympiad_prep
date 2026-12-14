"""Unit 1 -- Atmosphere Basics: the heat, moisture, pressure, wind and
stability ideas every later chapter uses.

Lesson chapter format (consumed by content/lesson_seed.py, same as the
Solar System chapters):
  unit           -> unit number (see UNITS in plan.py)
  name           -> the chapter's sub-topic name ("Meteorology: ...")
  description    -> one-line summary shown on the chapter card
  goals          -> "By the end of this chapter you can..." bullets
  sections       -> {"heading", "body", "infographic"?}; body is plain text
                    (blank line = new paragraph, "• " = bullet); an
                    infographic key (infographics.INFOGRAPHICS) is shown
                    under the section it explains
  word_bank      -> (word, kid-friendly meaning) for every jargon word
  key_facts      -> short note-sheet lines
  quick_check    -> (question, answer) self-test pairs
  cards          -> flashcards {term, badge (label, sub, color), analogy,
                    explanation, why}

Written in our own words from the 2027 Division B rules, with facts checked
against NOAA / National Weather Service and standard textbook values.
"""

from app.content.meteorology.svg import BLUE, COLD, GOLD, GREEN, ICE, PURPLE, RED, WARM

UNIT1 = [
    # ------------------------------------------------------------------ 1
    {
        "unit": 1,
        "name": "Meteorology: The Atmosphere, Heat & Latent Heat",
        "description": "Where weather happens (the troposphere and the tropopause lid), temperature scales, specific heat, and the hidden energy of evaporation and condensation that powers every storm.",
        "goals": [
            "Name the layers of the atmosphere and say where weather happens.",
            "Convert between Celsius, Fahrenheit and Kelvin.",
            "Explain sensible heat versus latent heat, and which phase changes warm or cool the air.",
            "Do a simple heat calculation with Q = m x c x temperature change or Q = m x L.",
            "Explain what 'adiabatic' means and why rising air cools.",
        ],
        "sections": [
            {
                "heading": "Where weather happens: the troposphere",
                "body": (
                    "The atmosphere is a thin blanket of gas around Earth. It is stacked in four main layers, and almost "
                    "all of the weather you have ever felt happens in the lowest one.\n\n"
                    "• The TROPOSPHERE reaches up about 12 km (8-9 km over the poles, 16-18 km over the tropics). It holds "
                    "nearly all of the water vapor and every storm cloud. Here the air gets colder as you climb, by about "
                    "6.5 degrees C for every kilometer.\n"
                    "• The STRATOSPHERE sits above it, up to about 50 km. Ozone absorbs sunlight's ultraviolet rays, so "
                    "this layer actually gets WARMER with height. Warm air on top of cold air does not want to rise, so the "
                    "stratosphere is very stable.\n"
                    "• The MESOSPHERE runs to about 85 km and is the coldest layer (about -90 C at the top). Meteors burn "
                    "up here.\n"
                    "• The THERMOSPHERE is above that: very thin air that gets hot. Auroras glow here.\n\n"
                    "The boundary between the troposphere and stratosphere is the TROPOPAUSE. Think of it as a lid. A "
                    "thunderstorm updraft rises until it hits the tropopause, then spreads out sideways into a flat anvil "
                    "shape. Only the strongest storms push a small bump (an OVERSHOOTING TOP) through the lid.\n\n"
                    "The tropopause is highest over the tropics and lowest over the poles, and higher in summer than winter "
                    "(warm air makes a taller column). That is why tropical thunderstorms and hurricanes grow so tall."
                ),
                "infographic": "atmosphere_layers",
            },
            {
                "heading": "Temperature scales",
                "body": (
                    "Weather maps and sounding diagrams use Celsius (C). U.S. public forecasts use Fahrenheit (F). Physics "
                    "formulas use Kelvin (K). A one-degree step in Celsius is the same size as one kelvin; a Fahrenheit "
                    "degree is only 5/9 as big.\n\n"
                    "• C = (F - 32) x 5/9\n"
                    "• F = C x 9/5 + 32\n"
                    "• K = C + 273.15\n\n"
                    "WORKED EXAMPLE: the dew point is 58 F. In Celsius that is (58 - 32) x 5/9 = 26 x 5/9 = 14.4 C, which "
                    "is 287.6 K.\n\n"
                    "WATCH OUT: when you convert a DIFFERENCE or a lapse rate (like 6.5 C per km), do not subtract 32. A "
                    "change of 1 C is a change of 1.8 F and also a change of 1 K."
                ),
            },
            {
                "heading": "Sensible heat, specific heat and why the ocean matters",
                "body": (
                    "SENSIBLE HEAT is heat you can sense with a thermometer: add it and the temperature goes up. How much "
                    "the temperature changes depends on the material. SPECIFIC HEAT is the energy needed to warm 1 kg of "
                    "something by 1 C.\n\n"
                    "• Water: about 4,186 J/(kg C)\n"
                    "• Air: about 1,005 J/(kg C)\n"
                    "• Dry soil and rock: about 800 J/(kg C)\n\n"
                    "Water holds about five times as much heat as soil for the same warming. Sunlight also soaks deep into "
                    "water and waves mix the heat downward, while land heats only a thin skin. So oceans and big lakes warm "
                    "and cool slowly, which keeps coastal climates mild. That stored summer heat is also the fuel for "
                    "hurricanes and lake-effect snow later in the year.\n\n"
                    "The formula: Q = m x c x (change in temperature), with Q in joules, m in kilograms and c the specific "
                    "heat."
                ),
            },
            {
                "heading": "Latent heat: the hidden fuel",
                "body": (
                    "LATENT heat means 'hidden' heat. When water changes between ice, liquid and vapor, it takes in or "
                    "gives off a lot of energy WITHOUT changing temperature.\n\n"
                    "• EVAPORATION (liquid to vapor) absorbs about 2.5 million joules per kg. That is why sweating or a wet "
                    "towel cools you: the water steals heat as it evaporates.\n"
                    "• CONDENSATION (vapor to liquid) releases the same 2.5 million J/kg back into the air. When a cloud "
                    "forms, that heat warms the cloud, helps it rise and feeds the storm.\n"
                    "• MELTING absorbs 3.34 x 10^5 J/kg; FREEZING releases it.\n"
                    "• SUBLIMATION (ice straight to vapor) absorbs about 2.83 x 10^6 J/kg; DEPOSITION (vapor straight to ice, "
                    "like frost) releases it. Sublimation is melting plus evaporating, so its number is the two added "
                    "together.\n\n"
                    "THE RULE: moving toward a more spread-out phase (ice to liquid to vapor) ABSORBS heat and cools the "
                    "surroundings. Moving toward a more packed phase (vapor to liquid to ice) RELEASES heat and warms the "
                    "surroundings.\n\n"
                    "How big is the energy? One centimeter of rain over one square kilometer is 10 million kg of water. "
                    "Condensing it releases 10^7 x 2.5 x 10^6 = 2.5 x 10^13 J, about the energy of 6,000 tons of TNT. A "
                    "hurricane releases that much over and over. Condensation heat is what powers thunderstorms and "
                    "hurricanes.\n\n"
                    "WORKED EXAMPLE: how much energy turns 50 g of ice at 0 C into water at 20 C? Melting: 50 x 80 cal/g = "
                    "4,000 cal. Warming: 50 x 1 x 20 = 1,000 cal. Total 5,000 cal. Melting dominates: it costs as much as "
                    "warming the same water by 80 C.\n\n"
                    "Snow melts slowly in sunshine because ice's latent heat is so large. Warm, HUMID air melts snow much "
                    "faster than warm dry air, because vapor condensing onto the cold snow gives it extra heat, while in "
                    "dry air the snow loses heat by sublimating."
                ),
                "infographic": "latent_heat",
            },
            {
                "heading": "Adiabatic: why rising air cools",
                "body": (
                    "An ADIABATIC process is one where no heat moves in or out of a blob of air (a PARCEL). Its temperature "
                    "changes only because its pressure changes.\n\n"
                    "• A rising parcel moves into lower pressure, expands, and uses its own energy to push the surrounding "
                    "air aside. It COOLS (adiabatic cooling).\n"
                    "• A sinking parcel is squeezed by higher pressure and WARMS (adiabatic or compressional warming).\n\n"
                    "Common trap: adiabatic cooling does not mean the air lost heat to something colder. No heat was "
                    "removed at all. Rising air is the main way the atmosphere cools enough to make clouds and rain in "
                    "bulk, which is why 'what lifts the air?' is the first question in storm forecasting."
                ),
            },
        ],
        "word_bank": [
            ("Troposphere", "The lowest layer of the atmosphere, where weather happens; temperature falls with height."),
            ("Tropopause", "The top of the troposphere; a lid that flattens storm tops into anvils."),
            ("Stratosphere", "The layer above the troposphere; ozone warms it, so it is very stable."),
            ("Specific heat", "How much energy it takes to warm 1 kg of a material by 1 degree C."),
            ("Sensible heat", "Heat you can measure with a thermometer; it changes the temperature."),
            ("Latent heat", "Hidden heat absorbed or released when water changes phase, with no temperature change."),
            ("Evaporation", "Liquid water turning to vapor; it absorbs heat and cools."),
            ("Condensation", "Vapor turning to liquid; it releases heat and warms the air."),
            ("Sublimation", "Ice turning straight to vapor (absorbs heat)."),
            ("Deposition", "Vapor turning straight to ice, like frost (releases heat)."),
            ("Adiabatic", "Changing temperature only because of pressure change, with no heat added or removed."),
            ("Parcel", "An imaginary blob of air that does not mix with its surroundings."),
        ],
        "key_facts": [
            "Troposphere: weather layer, 0 to ~12 km; cools ~6.5 C per km. Tropopause: ~16-18 km tropics, ~8-9 km poles.",
            "C = (F - 32) x 5/9;  K = C + 273.15;  a lapse rate is NOT converted with the 32.",
            "Specific heat: water 4,186; air 1,005; dry soil ~800 J/(kg C).  Q = m c dT.",
            "Latent heat: evaporation/condensation ~2.5 x 10^6 J/kg; melting/freezing 3.34 x 10^5; sublimation/deposition ~2.83 x 10^6.",
            "Toward vapor absorbs heat (cools); toward ice releases heat (warms). Condensation heat fuels storms.",
            "Rising air expands and cools; sinking air is compressed and warms (adiabatic).",
        ],
        "quick_check": [
            ("In which layer does nearly all weather happen?", "The troposphere."),
            ("A dew point is 41 F. What is that in Celsius?", "(41 - 32) x 5/9 = 5 C."),
            ("Does condensation warm or cool the surrounding air?", "It WARMS it: condensation releases about 2.5 x 10^6 J/kg."),
            ("Why do coastal cities have milder weather than inland cities?", "Water has a very high specific heat and mixes heat downward, so the ocean warms and cools slowly."),
            ("A parcel sinks from 5 km to the ground. Does it warm or cool?", "It warms, by compression (adiabatic warming)."),
        ],
        "cards": [
            {
                "term": "Troposphere",
                "badge": ("TROPO", "weather layer", GREEN),
                "analogy": "The kitchen where all the cooking happens.",
                "explanation": "The lowest layer of the atmosphere, up to about 12 km. It contains nearly all the water vapor and clouds, and the temperature falls about 6.5 C for every kilometer you climb.",
                "why": "Every storm in the Meteorology event lives in the troposphere; the tropopause above it caps how high storms can grow.",
            },
            {
                "term": "Tropopause",
                "badge": ("LID", "top of weather", GOLD),
                "analogy": "A ceiling that flattens a rising balloon.",
                "explanation": "The boundary between the troposphere and the stratosphere. It sits about 16-18 km up in the tropics and 8-9 km up near the poles. Above it temperature stops falling, so air can't keep rising.",
                "why": "It explains anvil clouds and why tropical storms are taller.",
            },
            {
                "term": "Latent heat",
                "badge": ("2.5M", "J per kg", WARM),
                "analogy": "A battery that charges when water evaporates and discharges when it condenses.",
                "explanation": "Energy taken in or released by a phase change with no temperature change. Evaporation and condensation are about 2.5 x 10^6 J/kg; melting and freezing 3.34 x 10^5 J/kg; sublimation and deposition about 2.83 x 10^6 J/kg.",
                "why": "Condensation heat is the main fuel of thunderstorms and hurricanes, and it is a favorite calculation question.",
            },
            {
                "term": "Specific heat",
                "badge": ("c", "J/(kg C)", BLUE),
                "analogy": "How big a bucket a material has for heat: water has a huge bucket.",
                "explanation": "The energy to warm 1 kg by 1 C. Water 4,186; air 1,005; dry soil about 800 J/(kg C). Q = m x c x (temperature change).",
                "why": "It explains sea breezes, mild coastal climates, and why warm ocean water fuels hurricanes.",
            },
            {
                "term": "Adiabatic cooling",
                "badge": ("EXPAND", "so it cools", ICE),
                "analogy": "A spray can feels cold because the gas expands.",
                "explanation": "A rising parcel enters lower pressure, expands and cools without losing heat to anything outside. Sinking air is compressed and warms.",
                "why": "It is why rising air makes clouds and why sinking air in a high is warm and dry.",
            },
            {
                "term": "Sublimation vs. deposition",
                "badge": ("ICE<>GAS", "skip liquid", PURPLE),
                "analogy": "Skipping the middle step on a staircase.",
                "explanation": "Sublimation is ice going straight to vapor (absorbs about 2.83 x 10^6 J/kg). Deposition is vapor going straight to ice, forming frost or ice crystals (releases the same).",
                "why": "Ice-crystal growth in clouds releases deposition heat, and snow can vanish by sublimating in dry wind.",
            },
        ],
    },
    # ------------------------------------------------------------------ 2
    {
        "unit": 1,
        "name": "Meteorology: Humidity, Dew Point & Air Pressure",
        "description": "Every way to measure moisture (mixing ratio, relative humidity, dew point, wet bulb), reading a sling psychrometer, and air pressure: units, barometers, and how pressure changes with height.",
        "goals": [
            "Tell the humidity measures apart and know which ones change when air warms or cools.",
            "Calculate relative humidity from mixing ratios and estimate a dew point.",
            "Read a sling psychrometer.",
            "Convert pressure between hPa, inHg and mmHg and apply the halving rule.",
            "Explain what rising and falling pressure usually mean.",
        ],
        "sections": [
            {
                "heading": "How much water is in the air?",
                "body": (
                    "There are many humidity measures because different jobs need different ones.\n\n"
                    "• VAPOR PRESSURE (e): the part of the air pressure caused by water vapor, in hPa.\n"
                    "• SATURATION: the most vapor the air can hold at a given temperature. It depends on temperature only.\n"
                    "• MIXING RATIO (w): grams of vapor per kilogram of DRY air. It does not change when unsaturated air "
                    "rises, sinks, warms or cools.\n"
                    "• SPECIFIC HUMIDITY: grams of vapor per kilogram of all the air (almost the same as mixing ratio).\n"
                    "• ABSOLUTE HUMIDITY: grams of vapor per cubic meter. It changes a little as air expands.\n"
                    "• RELATIVE HUMIDITY (RH): vapor present compared with the most possible at that temperature. "
                    "RH = actual / saturation x 100%.\n"
                    "• DEW POINT (Td): the temperature the air must be cooled to (at the same pressure and vapor) to "
                    "become saturated. It measures the ACTUAL amount of moisture.\n"
                    "• DEW-POINT DEPRESSION: temperature minus dew point. Zero means saturated.\n"
                    "• WET-BULB TEMPERATURE: the lowest temperature you can reach by evaporating water into the air.\n\n"
                    "Warm air can hold far more vapor: capacity rises about 7% per degree C, so it roughly doubles every "
                    "10 C. At 0 C air holds about 3.8 g/kg at most; at 30 C about 27.6 g/kg. Very cold air holds so little "
                    "vapor that arctic snow is light and fluffy with little water in it, while heavy snowstorms usually "
                    "need air near freezing."
                ),
                "infographic": "humidity_capacity",
            },
            {
                "heading": "RH versus dew point -- and why forecasters prefer dew point",
                "body": (
                    "Use these rules:\n\n"
                    "• Warming air with no new vapor LOWERS RH but leaves the dew point unchanged.\n"
                    "• Cooling air RAISES RH until it reaches its dew point; then dew, fog or cloud forms.\n"
                    "• Adding vapor (evaporation from a lake, transpiration, moist wind) raises the dew point and the RH.\n"
                    "• On a calm day, RH is highest near sunrise (coldest) and lowest in mid-afternoon, while the dew point "
                    "barely moves.\n"
                    "• Higher RH means a SMALLER gap between temperature and dew point, not a larger one.\n"
                    "• Dew point can never be higher than the air temperature.\n\n"
                    "WORKED EXAMPLE: air at 20 C has w = 7.0 g/kg near sea level. Saturation at 20 C is 14.9 g/kg, so RH = "
                    "7.0 / 14.9 = 47%. The dew point is where saturation equals 7.0 g/kg: about 8.5 C. Cool it to 10 C and "
                    "RH = 7.0 / 7.7 = 91%. The vapor did not change; only the capacity did.\n\n"
                    "QUICK DEW-POINT ESTIMATE (RH above ~50%): Td is about T - (100 - RH) / 5, in C.\n\n"
                    "SEVERE-WEATHER USE: surface dew points in the 60s F (16 C and up) are the usual moisture needed for "
                    "spring storms in the Plains; 70s F is tropical. Always compare dew points between places, not RH: "
                    "RH can fall while the air gets moister if the temperature rises faster.\n\n"
                    "DEW AND FROST: if a surface cools to a dew point above 0 C, liquid dew forms. If it cools to a frost "
                    "point below 0 C, white feathery frost forms by deposition. Dew that freezes is FROZEN DEW (clear ice "
                    "beads). The evening dew point is a good first guess for the overnight low, because once dew forms the "
                    "released latent heat slows the cooling."
                ),
            },
            {
                "heading": "Measuring humidity: the sling psychrometer",
                "body": (
                    "A PSYCHROMETER has two thermometers. The DRY BULB reads air temperature. The WET BULB has a wet cloth "
                    "wick; you whirl it (or blow air past it) and water evaporates from the wick, absorbing latent heat and "
                    "cooling the bulb. The drier the air, the faster the evaporation and the bigger the WET-BULB "
                    "DEPRESSION (dry minus wet).\n\n"
                    "• In saturated air nothing evaporates, so both readings match.\n"
                    "• The wet bulb is always between the dew point and the air temperature (Td <= Tw <= T).\n"
                    "• You look up RH in a psychrometric table using the dry-bulb temperature and the depression.\n\n"
                    "WORKED EXAMPLE: dry bulb 25 C, wet bulb 20 C. Depression = 5 C. The 25 C row and 5 C column give RH "
                    "about 63%. The dew point is about 17.5 C (Td < Tw < T: 17.5 < 20 < 25).\n\n"
                    "WHAT SPEEDS UP EVAPORATION: warmer water and air, drier air, more wind, and more exposed surface area. "
                    "Places near warm oceans and big lakes have higher dew points than deep continental interiors.\n\n"
                    "PRECIPITABLE WATER is the depth of liquid you would get if all the vapor in a column of air condensed. "
                    "Values over about 1.5-2 inches mark the very moist air behind flash floods."
                ),
            },
            {
                "heading": "Air pressure",
                "body": (
                    "Air pressure is the weight of the air above you. A BAROMETER measures it:\n\n"
                    "• A MERCURY BAROMETER (Torricelli, 1643) holds up a column of mercury; standard pressure supports 760 mm "
                    "(29.92 inches).\n"
                    "• An ANEROID BAROMETER uses a sealed metal capsule that flexes with pressure and has no liquid. An "
                    "altimeter is an aneroid barometer marked in feet.\n\n"
                    "STANDARD SEA-LEVEL PRESSURE: 1013.25 hPa = 1013.25 mb = 29.92 inHg = 760 mmHg = 101.325 kPa = 14.7 psi = "
                    "1 atm. (1 hPa equals 1 mb exactly; 1 inHg = 33.86 hPa; 1 mmHg = 1.333 hPa.) Normal sea-level values run "
                    "980 to 1040 hPa. Deep lows and hurricanes drop below 960; the strongest hurricanes fall below 900 (the record is about 870).\n\n"
                    "PRESSURE AND HEIGHT: pressure drops by about HALF every 5.5 km. So the 500 hPa level is near 5.5 km, "
                    "and the top of Mount Everest (8.85 km) has about a third of sea-level pressure, around 330 hPa. Near "
                    "the ground, pressure drops about 1 hPa per 8 m.\n\n"
                    "STATION vs. SEA-LEVEL PRESSURE: a barometer reads the pressure where it sits. To compare stations, "
                    "each reading is adjusted to sea level. Denver's station pressure is around 835 hPa on an ordinary day; "
                    "that only reflects its altitude. WORKED EXAMPLE: a station at 300 m reads 978 hPa; 300 / 8 is about 37, "
                    "so sea-level pressure is about 1015 hPa. Surface-map isobars use sea-level pressure, normally drawn every "
                    "4 hPa.\n\n"
                    "TRENDS: falling pressure usually means an approaching low (clouds, wind, rain); rising pressure means an "
                    "approaching high (clearing). Warm air is less dense, so a given pressure level sits higher in warm air "
                    "than in cold air, which is what upper-air highs and lows are made of."
                ),
                "infographic": "pressure_height",
            },
        ],
        "word_bank": [
            ("Mixing ratio", "Grams of water vapor per kilogram of dry air; stays the same as unsaturated air rises or sinks."),
            ("Saturation", "The air holds as much vapor as it can at that temperature; RH is 100%."),
            ("Relative humidity", "How full of vapor the air is compared with the maximum at its temperature, in percent."),
            ("Dew point", "The temperature to which air must be cooled to become saturated; measures actual moisture."),
            ("Dew-point depression", "Temperature minus dew point; zero means saturated."),
            ("Wet-bulb temperature", "The lowest temperature reachable by evaporating water into the air."),
            ("Psychrometer", "Two thermometers, one wet and one dry, used to find humidity."),
            ("Barometer", "An instrument that measures air pressure."),
            ("Aneroid barometer", "A barometer using a flexing sealed metal capsule; no liquid."),
            ("hPa / millibar", "Units of pressure; 1 hPa is exactly 1 mb. Standard sea level is 1013.25."),
            ("Station pressure", "The pressure actually measured at the station's altitude."),
            ("Precipitable water", "The depth of water if all the vapor in a column condensed."),
        ],
        "key_facts": [
            "Saturation vapor pressure rises ~7% per C: roughly doubles every 10 C (about 7 g/kg at 10 C, 14 at 20 C, 28 at 30 C).",
            "RH = actual / saturation x 100%. Warming lowers RH; cooling raises it; dew point stays the same.",
            "Td <= Tw <= T. Equal at saturation. Quick estimate: Td = T - (100 - RH) / 5.",
            "Mixing ratio and dew point stay constant as unsaturated air rises; RH does not.",
            "Standard pressure: 1013.25 hPa = 29.92 inHg = 760 mmHg = 101.325 kPa. 1 inHg = 33.86 hPa.",
            "Pressure halves about every 5.5 km (500 hPa near 5.5 km); about 1 hPa per 8 m near the ground.",
            "Plains severe weather needs surface dew points in the 60s F (16 C) or higher.",
        ],
        "quick_check": [
            ("Air cools overnight with no change in moisture. What happens to RH and dew point?", "RH rises; the dew point stays the same."),
            ("Dry bulb 20 C, wet bulb 17 C. Is the depression 3 C, and is the air saturated?", "The depression is 3 C and the air is not saturated (saturated air would have equal readings)."),
            ("A barometer reads 29.52 inHg. About how many hPa is that?", "29.52 x 33.86 = about 1000 hPa (just below standard)."),
            ("About what pressure would you expect at 11 km?", "About 250 hPa (two halvings of 1013)."),
            ("Why compare dew points instead of RH between two cities?", "RH depends on temperature too; the dew point measures the actual moisture."),
        ],
        "cards": [
            {
                "term": "Dew point",
                "badge": ("Td", "actual moisture", COLD),
                "analogy": "How far you must cool a glass of air before it starts to sweat.",
                "explanation": "The temperature the air must reach, at constant pressure and vapor content, to become saturated. It never exceeds the air temperature, and it stays constant when air warms or cools.",
                "why": "Forecasters use it to judge storm fuel: dew points above about 16 C (60s F) support Plains severe storms.",
            },
            {
                "term": "Relative humidity",
                "badge": ("RH", "% full", BLUE),
                "analogy": "How full a cup is compared with its size; warming the air makes the cup bigger.",
                "explanation": "Vapor present divided by the vapor needed for saturation at that temperature, times 100%. It falls when air warms and rises when it cools.",
                "why": "Highest near sunrise, lowest mid-afternoon; confusing RH with dew point is a classic test trap.",
            },
            {
                "term": "Mixing ratio",
                "badge": ("w", "g per kg", GREEN),
                "analogy": "A recipe: grams of water per kilogram of dry air.",
                "explanation": "Mass of vapor per mass of dry air. It stays constant as unsaturated air rises, sinks, warms or cools, which is why mixing-ratio lines are drawn on sounding diagrams.",
                "why": "It makes the LCL easy to find on a Stuve or Skew-T.",
            },
            {
                "term": "Wet-bulb temperature",
                "badge": ("Tw", "evaporation cools", ICE),
                "analogy": "The temperature of a wet T-shirt in the wind.",
                "explanation": "The lowest temperature air can be cooled to by evaporating water into it. It is always between the dew point and the air temperature, and equal to both at saturation.",
                "why": "A sling psychrometer uses it to find RH.",
            },
            {
                "term": "Standard pressure",
                "badge": ("1013", "hPa", GOLD),
                "analogy": "The 'normal' reading on the weather scale.",
                "explanation": "1013.25 hPa = 1013.25 mb = 29.92 inHg = 760 mmHg = 101.325 kPa = 14.7 psi at sea level.",
                "why": "Unit conversions are common calculator questions.",
            },
            {
                "term": "Halving rule",
                "badge": ("5.5 km", "half the air", PURPLE),
                "analogy": "Each 5.5 km climb throws away half the remaining air.",
                "explanation": "Pressure falls by about half for every 5.5 km: about 507 hPa at 5.5 km, 253 at 11 km. Mount Everest is about 330 hPa.",
                "why": "It quickly links pressure levels (500, 250 hPa) on upper-air charts to heights.",
            },
        ],
    },
    # ------------------------------------------------------------------ 3
    {
        "unit": 1,
        "name": "Meteorology: Wind & Global Circulation",
        "description": "The forces that make wind (pressure gradient, Coriolis, friction), geostrophic wind, why highs and lows spin the way they do, and the three-cell model of the planet's wind belts.",
        "goals": [
            "Explain the pressure-gradient, Coriolis and friction forces.",
            "Describe geostrophic wind and use Buys Ballot's law.",
            "Say which way air spirals around highs and lows in each hemisphere, and what weather each brings.",
            "Name the three circulation cells and the surface wind and pressure belts.",
        ],
        "sections": [
            {
                "heading": "The forces behind wind",
                "body": (
                    "Wind is air moving from higher toward lower pressure, bent by Earth's spin and slowed by the ground.\n\n"
                    "1. PRESSURE-GRADIENT FORCE (PGF). Uneven heating makes warm columns of air expand and cold ones "
                    "shrink, creating pressure differences. The PGF pushes air from high to low pressure, at right angles "
                    "to the ISOBARS (lines of equal pressure). Closely spaced isobars mean a steep gradient and strong wind; "
                    "widely spaced isobars mean light wind. The PGF is the only force that can start air moving.\n\n"
                    "2. CORIOLIS EFFECT. Earth spins under moving air, so wind seems to curve: to the RIGHT in the Northern "
                    "Hemisphere, to the LEFT in the Southern. It is zero at the equator and strongest at the poles, it grows "
                    "with wind speed, and it only changes direction, never speed. Tropical cyclones almost never form "
                    "within about 5 degrees of the equator because Coriolis is too weak to start them spinning. (It is far "
                    "too weak to decide which way a bathtub drains.)\n\n"
                    "3. FRICTION. In the lowest kilometer or so the ground drags on the air. Slower wind has weaker "
                    "Coriolis, so the PGF wins and the wind turns across the isobars toward low pressure: about 10-20 degrees "
                    "over smooth ocean and 20-45 degrees over rough land. That is why winds spiral into lows and out of "
                    "highs, and why winds are stronger over water than over forests and cities."
                ),
            },
            {
                "heading": "Geostrophic wind and Buys Ballot's law",
                "body": (
                    "Above the friction layer (roughly above 1 km), the PGF and Coriolis balance. The result is the "
                    "GEOSTROPHIC WIND, which blows PARALLEL to the isobars (or to the height lines on an upper-air chart), "
                    "with low pressure on the left in the Northern Hemisphere. That is why upper-air winds follow the "
                    "contours of a 500 hPa map, and closer contours mean faster winds.\n\n"
                    "When isobars curve, the balanced flow is the GRADIENT WIND: slower than geostrophic around a low and "
                    "faster around a high. In tiny, violent vortices such as tornadoes, Coriolis is negligible and the flow "
                    "is CYCLOSTROPHIC, so tornadoes can spin either way (though most Northern Hemisphere tornadoes are "
                    "counterclockwise because their parent storm is).\n\n"
                    "BUYS BALLOT'S LAW (field rule): in the Northern Hemisphere, stand with your back to the wind and low "
                    "pressure is on your LEFT. In the Southern Hemisphere it is on your right.\n\n"
                    "The geostrophic wind speed is Vg = (1 / (rho x f)) x (pressure change / distance), where f = 2 x omega "
                    "x sin(latitude), omega = 7.29 x 10^-5 per second, and rho is about 1.2 kg/m3. WORKED EXAMPLE: two "
                    "isobars 4 hPa apart are 200 km apart at 43 N: gradient = 400 Pa / 200,000 m = 0.002 Pa/m; f = 1.0 x "
                    "10^-4; Vg = 0.002 / (1.2 x 0.0001) = about 17 m/s (37 mph). Halve the spacing and the wind doubles."
                ),
            },
            {
                "heading": "Highs and lows",
                "body": (
                    "• A LOW (CYCLONE) in the Northern Hemisphere: air spirals COUNTERCLOCKWISE and INWARD. It converges, "
                    "rises, cools, and makes clouds, rain and storms. Divergence aloft keeps pulling air up and out.\n"
                    "• A HIGH (ANTICYCLONE): air spirals CLOCKWISE and OUTWARD. Air sinks, warms by compression and dries, so "
                    "skies are clear and winds light. Highs bring calm nights, frost, haze, inversions, and heat waves or "
                    "drought if they stall.\n"
                    "• In the Southern Hemisphere both directions reverse.\n"
                    "• A TROUGH is an elongated area of low pressure (dashed line on a surface map); a RIDGE is an elongated "
                    "high. Upper ridges hold warm air and fair weather; upper troughs hold cold air, and storms favor their "
                    "east side.\n\n"
                    "LINK TO THE UPPER AIR: a surface low can only deepen if divergence aloft removes air faster than "
                    "surface convergence supplies it. That divergence is found east of upper troughs, so surface lows sit "
                    "east of (ahead of) the upper trough. A low that stacks directly under the upper low loses that help "
                    "and weakens. Highs have light winds because balance limits how steep the gradient can get; the "
                    "strongest winds surround lows."
                ),
                "infographic": "highs_lows",
            },
            {
                "heading": "Global circulation: three cells",
                "body": (
                    "The equator gets far more sunlight than the poles, and the atmosphere moves heat poleward. In each "
                    "hemisphere there are three cells:\n\n"
                    "• HADLEY CELL (0-30 degrees): air rises at the equator (the ITCZ, a rainy low-pressure belt), flows "
                    "poleward aloft, sinks near 30 degrees (the dry SUBTROPICAL HIGHS and deserts), and returns at the "
                    "surface as the TRADE WINDS (from the northeast in the Northern Hemisphere).\n"
                    "• FERREL CELL (30-60 degrees): driven by the other two cells; surface WESTERLIES blow from the "
                    "southwest here. Midlatitude storms and the jet stream live at its poleward edge.\n"
                    "• POLAR CELL (60-90 degrees): cold air sinks at the pole and flows out as the POLAR EASTERLIES. The "
                    "POLAR FRONT near 60 degrees is where cold polar air meets warmer air.\n\n"
                    "PRESSURE BELTS: low at the equator, high near 30 degrees, low near 60 degrees, high at the poles. "
                    "Because of the westerlies, weather in the United States usually moves west to east. The belts shift "
                    "north in summer and south in winter."
                ),
                "infographic": "three_cell",
            },
        ],
        "word_bank": [
            ("Isobar", "A line on a map joining places with equal air pressure."),
            ("Pressure-gradient force", "The push that moves air from high to low pressure; stronger where isobars are close."),
            ("Coriolis effect", "Earth's spin bends moving air right in the Northern Hemisphere and left in the Southern."),
            ("Friction layer", "The lowest kilometer or so, where the ground slows and turns the wind."),
            ("Geostrophic wind", "Wind blowing parallel to straight isobars when the pressure-gradient and Coriolis forces balance."),
            ("Gradient wind", "Balanced wind following curved isobars."),
            ("Cyclone / Low", "A low-pressure center; air spirals in counterclockwise (Northern Hemisphere) and rises."),
            ("Anticyclone / High", "A high-pressure center; air sinks and spirals out clockwise (Northern Hemisphere)."),
            ("Trough / Ridge", "An elongated low / an elongated high."),
            ("Hadley cell", "The tropical circulation cell from the equator to about 30 degrees."),
            ("ITCZ", "The rainy band of rising air near the equator."),
            ("Westerlies", "The prevailing midlatitude winds, blowing from the west."),
        ],
        "key_facts": [
            "PGF starts the wind (high to low); tight isobars = strong wind. Coriolis: right in the NH, zero at the equator, changes direction only.",
            "Friction turns surface wind across isobars toward low pressure (10-20 over ocean, 20-45 over land).",
            "Geostrophic wind is parallel to isobars; NH low is on your left with your back to the wind (Buys Ballot).",
            "NH: low = counterclockwise and in (rising, stormy); high = clockwise and out (sinking, fair). SH reversed.",
            "Hadley 0-30, Ferrel 30-60, Polar 60-90. Trades (NE), westerlies (SW), polar easterlies (NE).",
            "Pressure: low at 0 and 60, high at 30 and the poles. U.S. weather generally moves west to east.",
        ],
        "quick_check": [
            ("Which force can start air moving?", "Only the pressure-gradient force."),
            ("You stand with your back to the wind in Kansas. Where is the low?", "On your left."),
            ("Why do tropical cyclones not form on the equator?", "The Coriolis effect is about zero there, so storms can't spin up."),
            ("What kind of weather comes with a surface high?", "Sinking air: clear skies, light wind, calm nights, possible haze and inversions."),
            ("What winds blow at 45 N at the surface?", "Westerlies, from the southwest."),
        ],
        "cards": [
            {
                "term": "Pressure-gradient force",
                "badge": ("PGF", "high to low", RED),
                "analogy": "A ball rolling downhill from a high hill to a low valley.",
                "explanation": "The force from pressure differences; it points from high to low pressure, perpendicular to isobars. Close isobars mean strong wind.",
                "why": "Reading isobar spacing is the fastest way to judge wind speed on a map.",
            },
            {
                "term": "Coriolis effect",
                "badge": ("CORIOLIS", "bends right (NH)", PURPLE),
                "analogy": "Throwing a ball across a spinning merry-go-round.",
                "explanation": "Earth's rotation deflects moving air to the right in the Northern Hemisphere and the left in the Southern. Zero at the equator, strongest at the poles; changes direction, not speed.",
                "why": "It gives storms their spin and creates the geostrophic wind.",
            },
            {
                "term": "Geostrophic wind",
                "badge": ("GEO", "parallel", GREEN),
                "analogy": "A tug-of-war that ends in a draw, so the rope goes sideways.",
                "explanation": "When PGF and Coriolis balance, wind blows parallel to straight isobars. Above about 1 km, winds follow the height lines on upper-air maps.",
                "why": "It tells you wind direction and speed from a pressure map.",
            },
            {
                "term": "Low (cyclone)",
                "badge": ("L", "in and up", COLD),
                "analogy": "A drain where air spirals in and gets pushed up.",
                "explanation": "In the Northern Hemisphere, air spirals counterclockwise and inward, converging, rising and cooling to make clouds and storms.",
                "why": "Every storm system in the event is built around a low.",
            },
            {
                "term": "High (anticyclone)",
                "badge": ("H", "down and out", WARM),
                "analogy": "A fountain of dry air that sinks and spreads out.",
                "explanation": "In the Northern Hemisphere, air sinks and spirals clockwise and outward, warming and drying: clear skies, light winds, inversions.",
                "why": "Highs set up heat waves, haze and calm nights; the winds are weaker than around lows.",
            },
            {
                "term": "Three-cell model",
                "badge": ("3 CELLS", "H F P", GOLD),
                "analogy": "Three conveyor belts moving heat from equator to pole.",
                "explanation": "Hadley (0-30), Ferrel (30-60) and Polar (60-90) cells, with trade winds, westerlies and polar easterlies and pressure lows at 0 and 60, highs at 30 and 90.",
                "why": "It explains deserts near 30 degrees, the rainy tropics and why storms track west to east.",
            },
        ],
    },
    # ------------------------------------------------------------------ 4
    {
        "unit": 1,
        "name": "Meteorology: Lift, Stability & Soundings",
        "description": "The four ways to lift air, lapse rates and stability, inversions and the cap, and how to read a Stuve diagram -- plus Skew-T, LCL and CAPE for State and National.",
        "goals": [
            "Name the four lifting mechanisms and the ingredients of severe storms.",
            "Compare a parcel's lapse rate with the environment to decide stability.",
            "Describe types of inversions and why a 'cap' matters.",
            "Read a Stuve diagram and find the LCL.",
            "(State/National) Explain LFC, EL, CAPE and CIN.",
        ],
        "sections": [
            {
                "heading": "Lift and the storm ingredients",
                "body": (
                    "Air cools enough to make clouds and rain mostly by RISING. There are four ways to lift it:\n\n"
                    "• CONVECTION: the sun heats the ground, and warm bubbles (thermals) rise on their own. Typical of "
                    "afternoon cumulus and isolated thunderstorms.\n"
                    "• OROGRAPHIC LIFT: wind pushes air up a mountain slope; rain and snow fall on the windward side and "
                    "the lee side is dry (a RAIN SHADOW).\n"
                    "• FRONTAL LIFT: a front's dense cold air acts like a wedge, forcing warm air up over it.\n"
                    "• CONVERGENCE: air flowing together has nowhere to go but up (sea breezes, the center of a low, "
                    "drylines).\n\n"
                    "THE INGREDIENTS: every storm needs MOISTURE (fuel), INSTABILITY (the air wants to keep rising) and "
                    "LIFT (a trigger). Organized severe storms (supercells, tornadoes) also need WIND SHEAR, a change in wind "
                    "speed or direction with height."
                ),
                "infographic": "lifting_mechanisms",
            },
            {
                "heading": "Lapse rates and stability",
                "body": (
                    "A LAPSE RATE is how fast temperature falls with height. Three matter:\n\n"
                    "• DRY ADIABATIC LAPSE RATE (DALR): an unsaturated parcel cools about 9.8 C per km (use 10). Its mixing "
                    "ratio stays constant, so the temperature-dew-point gap closes about 8 C per km.\n"
                    "• MOIST (SATURATED) ADIABATIC LAPSE RATE (MALR): once a parcel is saturated, condensation releases "
                    "latent heat, so it cools more slowly: about 4-7 C per km (often 6).\n"
                    "• ENVIRONMENTAL LAPSE RATE (ELR): how the real surrounding air cools, measured by a weather balloon "
                    "(average 6.5 C per km). The dry rate is always larger than the moist rate.\n\n"
                    "THE TEST: lift a parcel and compare it with its surroundings. Warmer than the environment, it keeps "
                    "rising (UNSTABLE). Colder, it sinks back (STABLE).\n\n"
                    "• ELR < MALR: ABSOLUTELY STABLE.\n"
                    "• MALR < ELR < DALR: CONDITIONALLY UNSTABLE: stable while dry, unstable once saturated and lifted far "
                    "enough. This is the usual severe-weather case.\n"
                    "• ELR > DALR: ABSOLUTELY UNSTABLE (usually only a thin layer over sun-baked ground).\n\n"
                    "WORKED EXAMPLE: surface 30 C, dew point 18 C, environment cools 7.5 C/km. The LCL (cloud base) is where "
                    "the 12 C gap closes at 8 C/km: 1.5 km, where the parcel is 30 - 15 = 15 C. The environment there is "
                    "18.75 C, so the parcel is colder and needs a push. Above the LCL the parcel cools 6 C/km and the "
                    "environment 7.5, so the gap closes 1.5 C per km: after 2.5 more km (4 km up) both are 0 C. That is the "
                    "LFC. Above it the parcel is warmer and surges up.\n\n"
                    "Latent heat also explains why more low-level moisture means more instability: a moister parcel has a "
                    "lower LCL and follows a warmer moist adiabat. ENTRAINMENT (mixing in dry outside air) weakens updrafts. "
                    "A layer with warm moist air under very dry air is CONVECTIVELY (POTENTIALLY) UNSTABLE and overturns "
                    "violently when lifted as a whole."
                ),
                "infographic": "lapse_rates",
            },
            {
                "heading": "Inversions and the cap",
                "body": (
                    "An INVERSION is a layer where temperature RISES with height: the most stable layer there is, because a "
                    "parcel pushed into it becomes colder than its surroundings and sinks back.\n\n"
                    "• RADIATION (NOCTURNAL) INVERSION: clear, calm nights; the ground chills the air touching it. Causes "
                    "fog, frost and trapped smoke, and burns off after sunrise.\n"
                    "• SUBSIDENCE INVERSION: sinking air in a high warms by compression above a cooler surface layer (the "
                    "California marine layer, the trade-wind inversion). Persistent haze and smog.\n"
                    "• FRONTAL INVERSION: warm air rides over cold air at a front. A warm layer over a cold one gives "
                    "freezing rain and sleet.\n"
                    "• THE CAP (elevated mixed layer): hot dry air heated over high terrain flows over moist Gulf air on the "
                    "southern Plains. A moderate cap holds storms back all day while energy builds, so the few storms that "
                    "break through (at a front or dryline) are explosive. Too strong a cap (700 hPa warmer than about 10-12 C) "
                    "means no storms at all.\n\n"
                    "The stratosphere is one huge inversion, which is why anvils flatten at the tropopause."
                ),
            },
            {
                "heading": "Stuve diagrams",
                "body": (
                    "A SOUNDING is the vertical profile of temperature, dew point and wind from a RADIOSONDE (a balloon "
                    "instrument launched at 00Z and 12Z). It is plotted on a thermodynamic diagram with temperature across "
                    "the bottom and pressure up the side (pressure stands in for height).\n\n"
                    "A STUVE DIAGRAM has five line families:\n"
                    "• ISOTHERMS: vertical lines of equal temperature.\n"
                    "• ISOBARS: horizontal lines of equal pressure (1000, 850, 700, 500, 300 hPa).\n"
                    "• DRY ADIABATS: straight lines sloping up to the left (constant potential temperature).\n"
                    "• MOIST ADIABATS: curved dashed lines, steep low down and bending toward the dry adiabats aloft.\n"
                    "• MIXING-RATIO LINES: nearly vertical dotted lines labeled in g/kg.\n\n"
                    "HOW TO READ IT: where the temperature and dew-point traces nearly touch, the layer is saturated (cloud); "
                    "where they are far apart, it is dry. To lift a surface parcel, follow the dry adiabat up from the "
                    "temperature and the mixing-ratio line up from the dew point. Where they cross is the LCL, the cloud "
                    "base. Above it, follow a moist adiabat. A temperature trace bending right (warmer) with height marks an "
                    "inversion.\n\n"
                    "POTENTIAL TEMPERATURE (theta) is the temperature a parcel would have if brought dry-adiabatically to "
                    "1000 hPa. It is constant along a dry adiabat, and theta rising with height means stable."
                ),
                "infographic": "stuve_diagram",
            },
            {
                "heading": "State & National only: Skew-T, LCL, LFC, CAPE",
                "body": (
                    "State and National tests add the SKEW-T log-P diagram. It shows the same information, but isotherms are "
                    "tilted 45 degrees to the right, so the temperature and dew-point lines are spread apart and easier to "
                    "read.\n\n"
                    "• LCL (Lifting Condensation Level): the height a lifted surface parcel becomes saturated; the cloud "
                    "base. A quick estimate is about 125 m for every degree C of temperature-dew-point gap "
                    "(12 C gap = 1,500 m).\n"
                    "• LFC (Level of Free Convection): the height above which the parcel is warmer than the environment and "
                    "rises freely.\n"
                    "• EL (Equilibrium Level): the height where the parcel again matches the environment; near the anvil top.\n"
                    "• CAPE (Convective Available Potential Energy): the positive area between the parcel path and the "
                    "environment from the LFC to the EL, in J/kg. More CAPE means stronger updrafts: under about 1,000 is "
                    "weak to modest, 1,000-2,500 is moderate, 2,500 or more is large.\n"
                    "• CIN (Convective Inhibition): the negative area below the LFC, the energy needed to push the parcel "
                    "up to it. A cap is a layer of CIN.\n\n"
                    "Updraft speed can be estimated as w = square root of (2 x CAPE): CAPE of 2,000 J/kg is about 63 m/s "
                    "at most; real updrafts are weaker because of entrainment."
                ),
            },
        ],
        "word_bank": [
            ("Lapse rate", "How fast temperature falls with height."),
            ("Dry adiabatic lapse rate", "How fast an unsaturated parcel cools as it rises: about 9.8 C per km."),
            ("Moist adiabatic lapse rate", "How fast a saturated parcel cools as it rises: about 4-7 C per km (often 6)."),
            ("Environmental lapse rate", "The real temperature change with height in the surrounding air."),
            ("Stable / unstable", "Stable air sinks a lifted parcel back; unstable air lets it keep rising."),
            ("Conditionally unstable", "Stable for dry air but unstable once saturated and lifted far enough."),
            ("Inversion", "A layer where temperature rises with height; very stable."),
            ("Cap", "A warm layer aloft that holds storms back until it is broken."),
            ("Radiosonde", "A balloon-borne instrument that measures temperature, humidity and wind."),
            ("Sounding", "A vertical profile of temperature, dew point and wind."),
            ("Wind shear", "A change in wind speed or direction with height."),
            ("LCL", "The lifting condensation level: the cloud base of a lifted parcel."),
            ("LFC", "The level above which a lifted parcel is warmer than its surroundings."),
            ("CAPE / CIN", "The energy available for storms / the energy that must be overcome first."),
        ],
        "key_facts": [
            "Lift: convection, orographic, frontal, convergence. Ingredients: moisture + instability + lift (+ shear for organized storms).",
            "DALR ~9.8 C/km (use 10); MALR ~4-7 (often 6); ELR average 6.5. DALR is always larger than MALR.",
            "ELR < MALR stable; MALR < ELR < DALR conditionally unstable; ELR > DALR absolutely unstable.",
            "Dry parcel: temperature-dew point gap closes ~8 C/km. LCL ~ 125 m x (T - Td in C).",
            "Inversion types: radiation, subsidence, frontal, and the cap (elevated mixed layer).",
            "Stuve lines: isotherms (vertical), isobars (horizontal), dry adiabats (straight), moist adiabats (curved), mixing ratio (near vertical).",
            "State/National: LCL, LFC, EL, CAPE (positive area), CIN (negative area), Skew-T.",
        ],
        "quick_check": [
            ("A surface parcel has T = 28 C and Td = 12 C. About how high is the LCL?", "The gap is 16 C; 125 x 16 = 2,000 m (2 km)."),
            ("What does a temperature trace bending to the right with height show on a sounding?", "An inversion."),
            ("Which is larger: the dry or the moist lapse rate? Why?", "The dry rate. Condensation heat slows the cooling of a saturated parcel."),
            ("What does a strong cap do on a spring afternoon?", "It holds storms off while heat and moisture build; storms that break through can be explosive."),
            ("Name the three ingredients of every thunderstorm.", "Moisture, instability and lift."),
        ],
        "cards": [
            {
                "term": "Lapse rate",
                "badge": ("C/km", "cooling rate", WARM),
                "analogy": "How steep the temperature staircase is going up.",
                "explanation": "The rate temperature falls with height. Dry adiabatic about 9.8 C/km; moist about 4-7 (often 6); environmental average 6.5.",
                "why": "Comparing the parcel's and environment's lapse rates is the stability test.",
            },
            {
                "term": "Conditionally unstable",
                "badge": ("COND.", "UNSTABLE", RED),
                "analogy": "A sleeping dog: calm until you wake it, then it goes.",
                "explanation": "The environmental lapse rate lies between the moist and dry rates: stable while the parcel is dry, but unstable after it is lifted to saturation and the LFC.",
                "why": "It is the usual setup for thunderstorms and is a standard sounding question.",
            },
            {
                "term": "Inversion",
                "badge": ("INV", "warm lid", PURPLE),
                "analogy": "A lid on a pot.",
                "explanation": "A layer where temperature rises with height. Types include radiation, subsidence, frontal, and the elevated-mixed-layer cap. It suppresses rising air and traps smoke and fog.",
                "why": "Inversions explain smog, fog, freezing rain and the explosive storms that break a cap.",
            },
            {
                "term": "LCL",
                "badge": ("LCL", "cloud base", ICE),
                "analogy": "The floor of the cloud where the air first turns foggy.",
                "explanation": "The level at which a lifted surface parcel becomes saturated. About 125 m per C of temperature-dew point gap. On a Stuve it is where the dry adiabat meets the mixing-ratio line.",
                "why": "It gives cloud-base height and is a State/National staple.",
            },
            {
                "term": "CAPE",
                "badge": ("CAPE", "J per kg", RED),
                "analogy": "The size of the fuel tank for a storm's updraft.",
                "explanation": "The positive area between the parcel and the environment from the LFC to the EL on a sounding. Larger CAPE means stronger updrafts; CIN is the negative area below.",
                "why": "State/National questions ask you to compare soundings by CAPE.",
            },
            {
                "term": "Stuve diagram",
                "badge": ("STUVE", "5 lines", GREEN),
                "analogy": "A map for a balloon's weather trip, with road families to follow.",
                "explanation": "A thermodynamic diagram with isotherms, isobars, dry adiabats, moist adiabats and mixing-ratio lines, used to plot soundings and lift parcels.",
                "why": "Reading it is allowed at all levels, so it appears on nearly every test.",
            },
        ],
    },
]
