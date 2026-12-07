"""Build the complete jSchools static site.

Run from this folder:

    python build.py

Every page is written as plain HTML next to this file. There is no framework
and no build step for the browser: the generated files can be opened directly
from disk or served by any static file server.
"""

import json
from pathlib import Path

import academy_pages
import course_pages
import info_pages
import render
from content import CATEGORIES, LANGUAGE_LIST
from render import esc, page_shell

ROOT = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# Small utilities
# ---------------------------------------------------------------------------

def write_page(relative_path, html):
    """Write one generated page and return it."""
    path = ROOT / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    return path


def page(title, description, body, *, active="", body_class="", page_name="", extra_scripts="", data_attrs=""):
    return page_shell(
        "",
        title,
        description,
        body,
        active=active,
        body_class=body_class,
        page=page_name,
        extra_scripts=extra_scripts,
        data_attrs=data_attrs,
    )


def language_page(title, description, body, *, body_class="", page_name="", extra_scripts="", data_attrs=""):
    return page_shell(
        "../",
        title,
        description,
        body,
        active="languages",
        body_class=body_class,
        page=page_name,
        extra_scripts=extra_scripts,
        data_attrs=data_attrs,
    )


# ---------------------------------------------------------------------------
# Search index
# ---------------------------------------------------------------------------

def search_entries():
    entries = [
        {
            "title": "jSchools home",
            "url": "index.html",
            "description": "Big code adventures for curious kids. Choose a language and start learning.",
            "kind": "page",
            "badge": "★",
            "tags": "home start beginner kids programming",
        },
        {
            "title": "All programming languages",
            "url": "languages.html",
            "description": "Compare all nine jSchools courses and pick your first language.",
            "kind": "page",
            "badge": "☰",
            "tags": "languages courses library choose compare",
        },
        {
            "title": "How to learn",
            "url": "how-to-learn.html",
            "description": "A gentle guide to learning code, choosing a first language, debugging and staying curious.",
            "kind": "page",
            "badge": "?",
            "tags": "guide learn study routine debugging parents grown ups",
        },
        {
            "title": "Quiz Zone",
            "url": "quiz-zone.html",
            "description": "A mixed twelve-question quiz drawn from every jSchools course.",
            "kind": "page",
            "badge": "★",
            "tags": "quiz challenge test questions mixed",
        },
        {
            "title": "Code Lab",
            "url": "code-lab.html",
            "description": "A live HTML, CSS and JavaScript playground that runs entirely in your browser.",
            "kind": "page",
            "badge": "▶",
            "tags": "code lab playground html css javascript editor live preview",
        },
        {
            "title": "Coding glossary",
            "url": "glossary.html",
            "description": "Plain-English definitions of coding words, from algorithm to variable.",
            "kind": "page",
            "badge": "A",
            "tags": "glossary dictionary words terms definitions reference",
        },
        {
            "title": "About jSchools",
            "url": "about.html",
            "description": "Why jSchools exists, how it stays safe, and the ideas behind the lessons.",
            "kind": "page",
            "badge": "♥",
            "tags": "about story safe privacy parents free",
        },
    ]

    for lang in LANGUAGE_LIST:
        entries.append(
            {
                "title": f"Learn {lang['name']}",
                "url": f"{lang['slug']}/index.html",
                "description": f"{lang['tagline']} {lang['summary']}",
                "kind": "course",
                "badge": lang["monogram"],
                "tags": (
                    f"{lang['name']} {lang['category_label']} course beginner "
                    + " ".join(lang["used_for"])
                ),
            }
        )

    for lang in LANGUAGE_LIST:
        for lesson in lang["lessons"]:
            entries.append(
                {
                    "title": f"{lang['name']}: {lesson['title']}",
                    "url": f"{lang['slug']}/{lesson['slug']}.html",
                    "description": lesson["summary"],
                    "kind": "lesson",
                    "badge": lang["monogram"],
                    "tags": (
                        f"{lang['name']} {lesson['nav']} {lesson['title']} "
                        f"{lesson['summary']} lesson beginner"
                    ),
                }
            )

    return entries


def write_search_index():
    data = search_entries()
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    output = (
        "/* Generated by build.py — do not edit by hand. */\n"
        "window.JSCHOOLS_SEARCH = " + payload + ";\n"
    )
    path = ROOT / "assets" / "search-index.js"
    path.write_text(output, encoding="utf-8")
    return len(data)


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------

def build():
    render.page_shell.languages = LANGUAGE_LIST

    written = []
    lesson_count = 0

    # --- Root pages -------------------------------------------------------
    written.append(write_page("index.html", page(
        "jSchools — Big code adventures for curious kids",
        "Learn real programming languages one tiny, friendly lesson at a time. Free beginner courses in Python, JavaScript, HTML & CSS, C, C++, C#, Java, SQL and COBOL for curious kids.",
        info_pages.home_page_body(),
        active="home",
        body_class="home-page",
        page_name="home",
    )))

    written.append(write_page("languages.html", page(
        "Programming languages for kids — jSchools",
        "Browse nine beginner-friendly programming courses: Python, JavaScript, HTML & CSS, C, C++, C#, Java, SQL and COBOL.",
        info_pages.languages_page_body(),
        active="languages",
        body_class="languages-page",
        page_name="languages",
    )))

    written.append(write_page("how-to-learn.html", page(
        "How to learn to code — jSchools",
        "A friendly field guide to learning programming: routines, choosing a first language, debugging and supporting a young coder.",
        academy_pages.how_to_learn_page_body(),
        active="learn",
        body_class="guide-page",
        page_name="how-to-learn",
    )))

    written.append(write_page("quiz-zone.html", page(
        "Quiz Zone — mixed coding quiz for kids — jSchools",
        "Take a friendly twelve-question coding quiz mixing ideas from Python, JavaScript, HTML & CSS, C, C++, C#, Java, SQL and COBOL.",
        academy_pages.quiz_zone_page_body(),
        active="quiz",
        body_class="quiz-page",
        page_name="quiz-zone",
    )))

    written.append(write_page("code-lab.html", page(
        "Code Lab — live HTML, CSS and JavaScript playground — jSchools",
        "Write and run HTML, CSS and JavaScript right in your browser. A free live coding playground for beginners, with nothing uploaded or shared.",
        academy_pages.code_lab_page_body(),
        active="lab",
        body_class="lab-page",
        page_name="code-lab",
        extra_scripts='<script src="assets/lab.js" defer></script>',
    )))

    written.append(write_page("glossary.html", page(
        "Coding glossary for beginners — jSchools",
        "Plain-English definitions of common coding words: algorithm, variable, loop, function, bug and many more.",
        info_pages.glossary_page_body(),
        active="",
        body_class="glossary-page",
        page_name="glossary",
    )))

    written.append(write_page("about.html", page(
        "About jSchools — free, private coding for kids",
        "jSchools is a free static learning site that gives kids a friendly first taste of real programming languages.",
        info_pages.about_page_body(),
        active="",
        body_class="about-page",
        page_name="about",
    )))

    written.append(write_page("404.html", page(
        "Page not found — jSchools",
        "This page went exploring. Head back to jSchools and pick a language to learn.",
        info_pages.not_found_page_body(),
        active="",
        body_class="not-found-page",
        page_name="404",
    )))

    # --- Courses and lessons ---------------------------------------------
    for lang in LANGUAGE_LIST:
        category = CATEGORIES[lang["category"]]
        folder = ROOT / lang["slug"]
        folder.mkdir(parents=True, exist_ok=True)

        hub_html = language_page(
            f"Learn {lang['name']} for beginners — jSchools",
            f"{lang['summary']} A free beginner {lang['name']} course with {len(lang['lessons'])} short lessons, quizzes and a final project.",
            course_pages.hub_page_body(lang, category, LANGUAGE_LIST),
            body_class="course-hub",
            page_name=f"hub-{lang['slug']}",
            data_attrs=f' data-course="{esc(lang["slug"])}"',
        )
        written.append(write_page(f"{lang['slug']}/index.html", hub_html))

        for index, lesson in enumerate(lang["lessons"]):
            lesson_html = language_page(
                f"{lesson['title']} — {lang['name']} course — jSchools",
                lesson["goal"],
                course_pages.lesson_page_body(lang, lesson, index, LANGUAGE_LIST),
                body_class="lesson-page",
                page_name="lesson",
                data_attrs=(
                    f' data-course="{esc(lang["slug"])}"'
                    f' data-lesson="{esc(lang["slug"])}/{esc(lesson["slug"])}"'
                ),
            )
            written.append(
                write_page(f"{lang['slug']}/{lesson['slug']}.html", lesson_html)
            )
            lesson_count += 1

    # --- Search index -----------------------------------------------------
    entry_count = write_search_index()

    # --- Friendly summary -------------------------------------------------
    print("jSchools build complete")
    print("-----------------------")
    print(f"Languages:      {len(LANGUAGE_LIST)}")
    print(f"Lessons:        {lesson_count}")
    print(f"Search entries: {entry_count}")
    print(f"HTML pages:     {len(written)}")
    print(f"Output folder:  {ROOT}")
    print()
    print("Preview locally:")
    print("  cd jschools")
    print("  python -m http.server 8000")
    print("  open http://localhost:8000")


if __name__ == "__main__":
    build()
