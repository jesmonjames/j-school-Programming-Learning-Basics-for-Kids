"""The jSchools content library."""

from . import c, cpp, csharp, java, javascript, python
from . import cobol, sql, web
from .course import build_course

CATEGORIES = {
    "starters": {
        "label": "Easy Starts",
        "title": "Friendly first languages",
        "description": "Readable, forgiving and perfect for a first real project.",
        "accent": "#2f6fde",
        "soft": "#e8f1ff",
    },
    "builders": {
        "label": "Game & App Makers",
        "title": "Build games and apps",
        "description": "Serious tools for creative projects, game engines and large apps.",
        "accent": "#7d2b8c",
        "soft": "#f4e6f8",
    },
    "data": {
        "label": "Data & Business",
        "title": "Work with real-world data",
        "description": "Ask questions of data, run reports and keep important systems moving.",
        "accent": "#0b7a8c",
        "soft": "#e1f7f7",
    },
    "power": {
        "label": "Close to the Machine",
        "title": "Go close to the machine",
        "description": "Fast, low-level languages that reveal how computers really work.",
        "accent": "#4a5fbf",
        "soft": "#e9ecff",
    },
}

CATEGORY_ORDER = ["starters", "builders", "data", "power"]

CORE_MODULES = [
    (python, ["python"]),
    (javascript, ["javascript"]),
    (cpp, ["cpp"]),
    (csharp, ["csharp"]),
    (java, ["java"]),
    (c, ["c"]),
]

CUSTOM_MODULES = [web, sql, cobol]

LANGUAGES = {}

for module, _ in CORE_MODULES:
    lang = dict(module.LANGUAGE)
    lang["lessons"] = build_course(lang)
    LANGUAGES[lang["slug"]] = lang

for module in CUSTOM_MODULES:
    lang = dict(module.LANGUAGE)
    LANGUAGES[lang["slug"]] = lang

for lang in LANGUAGES.values():
    lang["category_label"] = CATEGORIES[lang["category"]]["label"]

LANGUAGE_ORDER = [
    "python",
    "javascript",
    "web",
    "cpp",
    "csharp",
    "java",
    "sql",
    "cobol",
    "c",
]

LANGUAGE_LIST = [LANGUAGES[slug] for slug in LANGUAGE_ORDER]


def languages_by_category(category):
    return [lang for lang in LANGUAGE_LIST if lang["category"] == category]


def total_lessons():
    return sum(len(lang["lessons"]) for lang in LANGUAGE_LIST)
