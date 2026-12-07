"""Renders course landing pages and lesson pages."""

from render import (
    esc, icon, mascot_svg, render_blocks, render_quiz, slugify,
)

CATEGORY_TONE = {
    "starters": "Friendly first languages",
    "builders": "Make games and apps",
    "data": "Work with data",
    "power": "Go close to the machine",
}


def _minutes(lessons):
    return sum(lesson.get("minutes", 5) for lesson in lessons)


def _accent_style(lang):
    return f'--accent:{lang["accent"]};--soft:{lang["soft"]}'


def _code_preview(lang, lines=5):
    from render import highlight
    source = lang["hello"]["code"].splitlines()[:lines]
    return highlight("\n".join(source), lang.get("code_label", lang["name"]))


def hub_page_body(lang, category, languages):
    lessons = lang["lessons"]
    total = len(lessons)
    minutes = _minutes(lessons)
    style = _accent_style(lang)
    first = lessons[0]
    curriculum = []
    for index, lesson in enumerate(lessons, start=1):
        curriculum.append(
            f'<a class="curriculum-item" href="{lesson["slug"]}.html" data-lesson-id="{lang["slug"]}/{lesson["slug"]}">'
            f'<span class="cur-num">{index:02d}</span>'
            f'<span class="cur-copy"><strong>{lesson["nav"]} — {lesson["title"]}</strong>'
            f'<span>{lesson["summary"]}</span></span>'
            f'<span class="cur-time">{lesson.get("minutes", 5)} min</span>'
            f'<span class="cur-arrow" aria-hidden="true">→</span>'
            "</a>"
        )
    why_items = "".join(f"<li>{item}</li>" for item in lang["why"])
    use_items = "".join(f"<li>{item}</li>" for item in lang["used_for"])
    others = "".join(
        f'<a href="../{item["slug"]}/index.html" class="{"is-current" if item["slug"] == lang["slug"] else ""}">'
        f'<span class="lang-mini-mark" style="--mini:{item["accent"]}">{esc(item["monogram"])}</span>{esc(item["name"])}</a>'
        for item in languages
    )
    pre = _code_preview(lang)
    return f"""<section class="lang-hero" style="{style}">
  <div class="container lang-hero-grid">
    <div class="lang-hero-copy">
      <nav class="breadcrumbs" aria-label="Breadcrumb">
        <a href="../index.html">Home</a><span>/</span>
        <a href="../languages.html">Languages</a><span>/</span>
        <span aria-current="page">{esc(lang["name"])}</span>
      </nav>
      <span class="eyebrow"><span class="dot"></span>{esc(category["label"])}</span>
      <h1>Learn {esc(lang["name"])}</h1>
      <p class="lead">{esc(lang["tagline"])} {esc(lang["summary"])}</p>
      <div class="lang-hero-meta">
        <span class="pill">{icon("book")} Beginner</span>
        <span class="pill">{icon("play")} {total} lessons</span>
        <span class="pill">{icon("clock")} about {minutes} min</span>
      </div>
      <div class="lang-hero-actions">
        <a class="btn btn-primary btn-lg" href="{first["slug"]}.html">Start lesson 1 {icon("arrow")}</a>
        <a class="btn" href="#curriculum">See the lessons</a>
      </div>
    </div>
    <div class="lang-hero-art" aria-hidden="true">
      <div class="big-logo-card">
        <div class="lang-logo" style="--accent:{lang["accent"]};--soft:#fffdf8">{esc(lang["monogram"])}</div>
        <div class="big-logo-sticker">{total}<br>LESSONS</div>
      </div>
      <div class="lang-hero-code">{pre}</div>
    </div>
  </div>
</section>

<div class="container hub-shell" style="{style}">
  <div class="hub-main">
    <section class="hub-section">
      <span class="eyebrow"><span class="dot"></span>The big picture</span>
      <h2>What is {esc(lang["name"])}?</h2>
      <p>{lang["description"]}</p>
      <div class="callout callout-fun">
        <span class="callout-title">Fun fact</span>
        <p>{lang["fun_fact"]}</p>
      </div>
    </section>

    <section class="hub-section">
      <h2>Why learn {esc(lang["name"])}?</h2>
      <ul>{why_items}</ul>
      <h3>What can you build?</h3>
      <ul>{use_items}</ul>
    </section>

    <section class="hub-section" id="curriculum">
      <div class="category-heading">
        <div>
          <span class="eyebrow"><span class="dot"></span>Course map</span>
          <h2>What you'll learn</h2>
        </div>
        <span class="pill">{icon("book")} {total} bite-size lessons</span>
      </div>
      <p>Start at the top and work downward. Every lesson ends with a quick quiz and a small challenge.</p>
      <div class="curriculum-list">
        {"".join(curriculum)}
      </div>
    </section>

    <section class="hub-section">
      <div class="tip-banner">
        <span class="tip-badge" aria-hidden="true">★</span>
        <div>
          <h3>Ready to write real code?</h3>
          <p>Your progress is saved in this browser, so you can close the page and come back whenever you like.</p>
        </div>
      </div>
    </section>

    <section class="hub-section">
      <h2>Other languages to explore</h2>
      <div class="lang-switcher">{others}</div>
    </section>
  </div>

  <aside class="hub-aside" aria-label="Course details">
    <div class="hub-card hub-card-sun">
      <h3>At a glance</h3>
      <ul class="fact-list">
        <li><strong>Level</strong><span>Beginner</span></li>
        <li><strong>Lessons</strong><span>{total}</span></li>
        <li><strong>Time</strong><span>About {minutes} minutes</span></li>
        <li><strong>Setup</strong><span>{esc(lang["setup_label"])}</span></li>
        <li><strong>Superpower</strong><span>{esc(lang["superpower"])}</span></li>
      </ul>
    </div>
    <div class="hub-card">
      <h3>Your progress</h3>
      <div class="hub-progress-copy">
        <span>Course complete</span>
        <span data-progress-text>0 / {total} done</span>
      </div>
      <div class="progress-track" data-course-progress="{lang["slug"]}" data-total="{total}">
        <div class="progress-fill"></div>
      </div>
      <a class="btn btn-primary btn-block" style="margin-top:1rem" href="{first["slug"]}.html">Start learning {icon("arrow")}</a>
    </div>
    <div class="hub-card">
      <h3>Need a hand?</h3>
      <p style="font-size:.86rem;color:var(--ink-2);margin-bottom:.8rem">Stuck? Try the Code Lab for a live playground, or visit the glossary for plain-English definitions.</p>
      <a class="btn btn-sm" href="../code-lab.html">Open Code Lab</a>
    </div>
  </aside>
</div>"""


def lesson_page_body(lang, lesson, lesson_index, languages):
    lessons = lang["lessons"]
    total = len(lessons)
    position = lesson_index + 1
    path_id = f'{lang["slug"]}/{lesson["slug"]}'
    style = _accent_style(lang)

    nav_items = []
    for index, item in enumerate(lessons, start=1):
        current = ' aria-current="page"' if item["slug"] == lesson["slug"] else ""
        nav_items.append(
            f'<li><a class="lesson-link{" is-current" if item["slug"] == lesson["slug"] else ""}" '
            f'href="{item["slug"]}.html" data-lesson-id="{lang["slug"]}/{item["slug"]}"{current}>'
            f'<span class="lesson-index">{index:02d}</span>'
            f'<span>{esc(item["nav"])}</span></a></li>'
        )

    if lesson_index > 0:
        prev = lessons[lesson_index - 1]
        prev_link = f'{prev["slug"]}.html'
        prev_label = f'Previous · {prev["nav"]}'
        prev_title = prev["title"]
    else:
        prev_link = "index.html"
        prev_label = f'{lang["name"]} course home'
        prev_title = "Course overview"
    if lesson_index < total - 1:
        nxt = lessons[lesson_index + 1]
        next_link = f'{nxt["slug"]}.html'
        next_label = f'Next · {nxt["nav"]}'
        next_title = nxt["title"]
    else:
        next_link = "index.html"
        next_label = "Course complete"
        next_title = "Back to the course overview"

    completion_next = (
        f'<a class="btn" href="{next_link}">{next_title} {icon("arrow")}</a>'
        if lesson_index < total - 1
        else f'<a class="btn" href="../quiz-zone.html">Try the mixed quiz {icon("arrow")}</a>'
    )

    breadcrumbs = (
        f'<nav class="breadcrumbs" aria-label="Breadcrumb">'
        f'<a href="../index.html">Home</a><span>/</span>'
        f'<a href="../languages.html">Languages</a><span>/</span>'
        f'<a href="index.html">{esc(lang["name"])}</a><span>/</span>'
        f'<span aria-current="page">{esc(lesson["nav"])}</span></nav>'
    )

    return f"""<div class="course-shell" style="{style}">
  <aside class="course-sidebar" id="courseSidebar" data-course-sidebar aria-label="{esc(lang["name"])} course lessons">
    <div class="sidebar-card">
      <a class="sidebar-course-head" href="index.html">
        <span class="lang-logo" style="--accent:{lang["accent"]};--soft:{lang["soft"]}">{esc(lang["monogram"])}</span>
        <span>
          <strong>{esc(lang["name"])}</strong>
          <small>Foundation course</small>
        </span>
      </a>
      <button class="sidebar-close" type="button" data-course-close aria-label="Close course menu">×</button>
      <div class="sidebar-progress" data-course-progress="{lang["slug"]}" data-total="{total}">
        <div class="sidebar-progress-top">
          <span>Your progress</span>
          <span data-progress-text>0 / {total} done</span>
        </div>
        <div class="progress-track"><div class="progress-fill"></div></div>
      </div>
      <nav aria-label="Lessons in this course">
        <ol class="lesson-nav">{"".join(nav_items)}</ol>
      </nav>
      <div class="sidebar-links">
        <a href="index.html"><span>Course overview</span><span aria-hidden="true">→</span></a>
        <a href="../quiz-zone.html"><span>Mixed quiz</span><span aria-hidden="true">→</span></a>
        <a href="../glossary.html"><span>Glossary</span><span aria-hidden="true">→</span></a>
      </div>
    </div>
  </aside>
  <div class="sidebar-backdrop" data-course-backdrop></div>

  <div class="course-main">
    <div class="course-topline">
      {breadcrumbs}
      <button class="course-menu-toggle" type="button" data-course-open aria-expanded="false" aria-controls="courseSidebar">
        <span aria-hidden="true"></span> Lessons
      </button>
    </div>

    <article class="lesson">
      <header class="lesson-header">
        <div class="lesson-kicker">
          <span>{esc(lang["name"])} course</span>
          <span class="dot" aria-hidden="true"></span>
          <span>Lesson {position} of {total}</span>
        </div>
        <h1>{lesson["title"]}</h1>
        <p class="lesson-goal">{lesson["goal"]}</p>
        <div class="lesson-meta">
          <span class="pill">Beginner</span>
          <span class="pill">{icon("clock")} {lesson.get("minutes", 5)} min read</span>
          <span class="pill">{icon("sparkle")} {position} of {total}</span>
        </div>
      </header>

      <div class="lesson-body">
        {render_blocks(lesson["body"])}
      </div>

      {render_quiz(lesson, lesson["quiz"])}

      <section class="lesson-complete-box">
        <div>
          <h2>Lesson finished?</h2>
          <p>Mark it complete to earn 10 XP and keep your progress in this browser.</p>
        </div>
        <button class="btn btn-primary mark-done" type="button" data-mark-done="{path_id}" aria-pressed="false">
          {icon("check")}<span class="mark-label">Mark lesson complete</span>
        </button>
      </section>

      <nav class="lesson-pager" aria-label="Lesson navigation">
        <a class="pager-link" href="{prev_link}">
          <span class="pager-label">← {prev_label}</span>
          <strong>{prev_title}</strong>
        </a>
        <a class="pager-link pager-link-next" href="{next_link}">
          <span class="pager-label">{next_label} →</span>
          <strong>{next_title}</strong>
        </a>
      </nav>

      <div style="margin-top:1.1rem">{completion_next}</div>
    </article>
  </div>
</div>"""
