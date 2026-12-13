"""Deterministic seed for the Meteorology study material.

The event's material is a structured study plan (plan.py) of lesson chapters
(lessons_unit*.py) with flashcards and SVG infographics, written from the
2027 Division B rules. The generic machinery -- the one-time wipe of the
older Meteorology chapters, and the chapter/flashcard/infographic sync --
lives in content/lesson_seed.py and is shared with Solar System.
"""

from app.content.lesson_seed import LessonPack, seed_lesson_pack
from app.content.meteorology.infographics import INFOGRAPHICS
from app.content.meteorology.plan import CHAPTERS, UNITS, plan_json
from app.content.meteorology.svg import badge_svg, data_url

CONTENT_KEY = "meteorology_content_version"
CONTENT_VERSION = "lessons-v1"
SOURCE_URL = "https://www.weather.gov/"

PACK = LessonPack(
    event_name="Meteorology",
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


def seed_meteorology_learning_content() -> None:
    seed_lesson_pack(PACK)
