"""Deterministic seed for the Solar System study material.

The event's material is a structured study plan (plan.py) of lesson
chapters (lessons_unit1..6.py, plus lessons_2027.py for the rest of the 2027
rules), built from the coach-supplied source reader and scioly.org wiki with
duplicates removed. The generic machinery -- the one-time wipe, the
chapter/flashcard/infographic sync -- lives in content/lesson_seed.py and is
shared with the other events that ship a study plan (Meteorology).
"""

from app.content.lesson_seed import LessonPack, seed_lesson_pack
from app.content.solar_system.infographics import INFOGRAPHICS
from app.content.solar_system.plan import CHAPTERS, UNITS, plan_json
from app.content.solar_system.svg import badge_svg, data_url

CONTENT_KEY = "solar_system_content_version"
CONTENT_VERSION = "lessons-v1"
SOURCE_URL = "https://scioly.org/wiki/Solar_System"

PACK = LessonPack(
    event_name="Solar System",
    content_key=CONTENT_KEY,
    content_version=CONTENT_VERSION,
    source_url=SOURCE_URL,
    chapters=CHAPTERS,
    units=UNITS,
    plan_json=plan_json,
    infographics=INFOGRAPHICS,
    badge_svg=badge_svg,
    data_url=data_url,
)


def seed_solar_system_learning_content() -> None:
    seed_lesson_pack(PACK)
