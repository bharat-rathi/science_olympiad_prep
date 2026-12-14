"""The structured study plan for the Meteorology event.

Built from the 2027 Division B Meteorology rules (Severe Weather & Storms)
and organized the way the topic list builds on itself: the atmosphere
basics first, then observing and forecasting, what sets storms up, each
kind of hazard, and finally test-day skills. Every fact is taught in
exactly one chapter, and each chapter only uses ideas from earlier ones.
The plan is shown to students on the Meteorology event page; units that
have no chapters yet are left out of it.
"""

from app.content.meteorology.lessons_unit1 import UNIT1
from app.content.meteorology.lessons_unit2 import UNIT2
from app.content.meteorology.lessons_unit3 import UNIT3
from app.content.meteorology.lessons_unit4 import UNIT4
from app.content.meteorology.lessons_unit5 import UNIT5
from app.content.meteorology.lessons_unit6 import UNIT6

UNITS = [
    {
        "number": 1,
        "title": "Atmosphere Basics",
        "summary": "The toolkit: heat and latent heat, humidity and pressure, wind and global circulation, and lift, stability and soundings.",
    },
    {
        "number": 2,
        "title": "Observing & Forecasting",
        "summary": "Instruments, Doppler radar and satellite, then surface maps, station models, METARs, hodographs and computer models.",
    },
    {
        "number": 3,
        "title": "What Sets Up Storms",
        "summary": "Air masses, fronts, cyclones and jet streams, ocean and lake influence, atmospheric rivers, terrain, and severe-weather clouds.",
    },
    {
        "number": 4,
        "title": "Thunderstorm Hazards",
        "summary": "Thunderstorm types and supercells, lightning, hail and heavy rain, damaging winds, and tornadoes.",
    },
    {
        "number": 5,
        "title": "Tropical, Winter & Long-Lived Weather",
        "summary": "Hurricane formation, structure and surge, then blizzards, nor'easters, lake-effect snow and ice storms, droughts, heat waves and fire weather.",
    },
    {
        "number": 6,
        "title": "Test Day",
        "summary": "Hazards and safety, the 2027 historic cases, common pitfalls, and how tournaments test this event.",
    },
]

CHAPTERS = UNIT1 + UNIT2 + UNIT3 + UNIT4 + UNIT5 + UNIT6

INTRO = (
    "Welcome to Meteorology! The 2027 topic is Severe Weather & Storms, and at least half of every test is built on "
    "reading maps, radar, satellite images, soundings and tables. This study plan has "
    f"{len(CHAPTERS)} chapters so far, in units that build on each other: start at Chapter 1 and work forward."
)

HOW_TO_STUDY = [
    "Read the Lesson tab slowly. Tap any underlined word to see what it means, and tap a picture to zoom in.",
    "Check the Word bank tab for every new science word in the chapter.",
    "Use the Flashcards to review, then try the Quick check questions before peeking at the answers.",
    "Copy the 'Note-sheet facts' into your three-ring binder -- it is your one allowed resource, together with a U.S. map with state names.",
    "Stuck? Type your question in 'Ask a question'. It searches the lessons first, and you can ask the AI tutor if the lessons don't answer it.",
    "Data interpretation is at least half of the test: after each chapter, look for a real map, radar image or sounding and practice reading it.",
    "Two Class II calculators are allowed, so practice the unit conversions and lapse-rate arithmetic until they are quick.",
    "Skew-T diagrams, LCL, CAPE and IDF curves only appear at State and National.",
]


def plan_json() -> dict:
    """The Meteorology event's study plan, stored as the parent topic's
    lesson_json (kind "plan") and rendered on its student page."""
    units = []
    for unit in UNITS:
        chapters = [
            {"name": chapter["name"], "description": chapter["description"]}
            for chapter in CHAPTERS
            if chapter["unit"] == unit["number"]
        ]
        if chapters:
            units.append({**unit, "chapters": chapters})
    return {"kind": "plan", "intro": INTRO, "how_to_study": HOW_TO_STUDY, "units": units}
