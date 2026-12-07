"""Static pages for the home, language library, glossary, about and 404."""

from render import esc, highlight, icon, mascot_svg, spark_svg
from content import CATEGORIES, CATEGORY_ORDER, LANGUAGE_LIST, languages_by_category


def _lang_link(lang, root=""):
    return f'{root}{lang["slug"]}/index.html'


def language_card(lang, root=""):
    total = len(lang["lessons"])
    return f"""<a class="lang-card" href="{_lang_link(lang, root)}" style="--accent:{lang["accent"]};--soft:{lang["soft"]}" data-course-card="{lang["slug"]}" data-total="{total}">
  <div class="lang-card-top">
    <span class="lang-logo" aria-hidden="true">{esc(lang["monogram"])}</span>
    <span class="lang-cat">{esc(lang["category_label"])}</span>
  </div>
  <h3>{esc(lang["name"])}</h3>
  <p>{esc(lang["summary"])}</p>
  <div class="lang-card-bottom">
    <span class="lang-meta"><span>{icon("book")} {total} lessons</span><span>Beginner</span></span>
    <span class="lang-arrow" aria-hidden="true">→</span>
  </div>
  <div class="card-progress"><div class="card-progress-fill"></div></div>
  <span class="card-progress-copy"></span>
</a>"""


def home_page_body():
    total = sum(len(lang["lessons"]) for lang in LANGUAGE_LIST)
    cards = "".join(language_card(lang) for lang in LANGUAGE_LIST)
    hero_code = highlight(
        'name = "future coder"\npower = "curiosity"\n\nfor day in range(3):\n    print("Keep coding,", name)',
        "Python",
    )
    return f"""<section class="hero">
  <div class="container hero-inner">
    <div class="hero-copy">
      <span class="hero-eyebrow"><span aria-hidden="true">✦</span> Built for curious kids · ages 9+</span>
      <h1>Big code adventures for <span class="squiggle">curious kids</span>.</h1>
      <p class="hero-lead">Learn real programming languages one tiny, friendly lesson at a time. Build games, websites, apps and databases — no experience needed.</p>
      <div class="hero-actions">
        <a class="btn btn-primary btn-lg" href="python/intro.html">Start with Python {icon("arrow")}</a>
        <a class="btn btn-lg" href="languages.html">Explore {len(LANGUAGE_LIST)} languages</a>
      </div>
      <div class="hero-note">
        <span>{icon("check")} Free forever</span>
        <span>{icon("check")} No sign-up</span>
        <span>{icon("check")} Learn at your own pace</span>
      </div>
    </div>
    <div class="hero-art" aria-label="A code editor and Byte the friendly robot">
      <div class="hero-blob" aria-hidden="true"></div>
      {spark_svg("hero-spark hero-spark-one")}
      {spark_svg("hero-spark hero-spark-two")}
      <div class="hero-code">
        <div class="hero-code-bar"><span></span><span></span><span></span><em>mission.py</em></div>
        <pre><code>{hero_code}</code></pre>
      </div>
      <div class="float-card float-card-one">{icon("star")}<div>Lesson complete!<small>+10 XP</small></div></div>
      <div class="float-card float-card-two">{icon("sparkle")}<div>{total}+ tiny lessons<small>Big ideas inside</small></div></div>
      <div class="float-card float-card-three">{icon("terminal")}<div>No install needed<small>Just curiosity</small></div></div>
      {mascot_svg()}
    </div>
  </div>
</section>

<div class="trust-strip">
  <div class="container trust-inner">
    <p><span>One friendly robot.</span> Nine real languages. Zero boring bits.</p>
    <div><span>No ads</span><span>No accounts</span><span>No tracking</span></div>
  </div>
</div>

<section class="section" id="languages">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow"><span class="dot"></span>The language menu</span>
        <h2>Find your coding superpower</h2>
        <p>Every course starts from zero and builds up in small steps. Pick the language that matches the things you want to make.</p>
      </div>
      <a class="btn btn-sm" href="languages.html">See every course {icon("arrow")}</a>
    </div>
    <div class="language-grid">{cards}</div>
  </div>
</section>

<section class="section band">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow"><span class="dot"></span>Why it clicks</span>
        <h2>Learning that feels like play</h2>
        <p>No giant textbooks. No confusing jargon. Just clear explanations, real code you can read, and quick wins to keep you moving.</p>
      </div>
    </div>
    <div class="feature-grid">
      <article class="feature-card">
        <div class="feature-icon">{icon("bolt")}</div>
        <h3>Tiny lessons, big wins</h3>
        <p>Each lesson takes about five minutes and teaches one idea properly. Perfect for a break between other things.</p>
      </article>
      <article class="feature-card">
        <div class="feature-icon">{icon("check")}</div>
        <h3>Quiz yourself</h3>
        <p>Quick, friendly questions at the end of every lesson. No timer, no pressure, and useful explanations every time.</p>
      </article>
      <article class="feature-card">
        <div class="feature-icon">{icon("terminal")}</div>
        <h3>Try it live</h3>
        <p>Open the Code Lab to edit HTML, CSS and JavaScript and see the result instantly — right inside your browser.</p>
      </article>
      <article class="feature-card">
        <div class="feature-icon">{icon("star")}</div>
        <h3>Collect stars as you go</h3>
        <p>Mark lessons complete to earn XP. Your progress lives in this browser, so you can return without an account.</p>
      </article>
    </div>
  </div>
</section>

<section class="section section-tight">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow"><span class="dot"></span>How it works</span>
        <h2>Three steps to your first project</h2>
      </div>
    </div>
    <div class="steps-grid">
      <article class="step-card">
        <span class="step-number">1</span>
        <h3>Pick a language</h3>
        <p>Start with Python for friendly foundations, HTML & CSS for websites, or C# for games. There is no wrong first choice.</p>
      </article>
      <article class="step-card">
        <span class="step-number">2</span>
        <h3>Learn one bite</h3>
        <p>Read a short lesson, study a real example, and take the quick quiz. Stop whenever your brain needs a snack.</p>
      </article>
      <article class="step-card">
        <span class="step-number">3</span>
        <h3>Build something</h3>
        <p>Finish the course project, then change it to make it yours. Finished projects are proof that the ideas stuck.</p>
      </article>
    </div>
  </div>
</section>

<section class="section band-mint">
  <div class="container peek-grid">
    <div class="peek-copy">
      <span class="eyebrow"><span class="dot"></span>A peek inside</span>
      <h2>Short explanations. Real code. Zero fluff.</h2>
      <p>Every lesson follows the same friendly rhythm: a big idea, a clear example, a useful warning and a tiny challenge.</p>
      <ul class="peek-list">
        <li>Ideas explained with everyday analogies.</li>
        <li>Code examples with real output, not mystery boxes.</li>
        <li>A quick quiz that explains every answer.</li>
        <li>A challenge that gets you typing, not just reading.</li>
      </ul>
      <a class="btn btn-primary" href="python/variables.html">Try a full lesson {icon("arrow")}</a>
    </div>
    <div class="lesson-preview" aria-label="Preview of a variables lesson">
      <p class="lesson-preview-tag">Python · Lesson 3</p>
      <h3>Variables are labelled boxes</h3>
      <p>They give names to values so your program can remember and reuse them.</p>
      <div class="code-card">
        <div class="code-card-head">
          <span class="code-label"><span class="code-dots"><span></span><span></span><span></span></span> variables in action</span>
        </div>
        <pre><code>{highlight('name = "Maya"\nage = 11\nprint("Hi,", name)\nprint("Age:", age)', "Python")}</code></pre>
      </div>
      <p style="font-weight:800;margin-bottom:.45rem">What does the first print line show?</p>
      <div class="preview-choices">
        <div class="preview-choice">A. <span>name</span></div>
        <div class="preview-choice is-correct">B. <span>Hi, Maya</span> <span aria-hidden="true">✓</span></div>
        <div class="preview-choice">C. <span>Age: 11</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow"><span class="dot"></span>More ways to play</span>
        <h2>When you want to stretch your brain</h2>
      </div>
    </div>
    <div class="tool-grid">
      <article class="tool-card tool-card-quiz">
        <h2>Quiz Zone</h2>
        <p>A mixed challenge from every course. Twelve questions, instant feedback and absolutely no pressure.</p>
        <a class="btn" href="quiz-zone.html">Take the quiz {icon("arrow")}</a>
        <div class="tool-art" aria-hidden="true">{icon("star")}</div>
      </article>
      <article class="tool-card tool-card-lab">
        <h2>Code Lab</h2>
        <p>A live HTML, CSS and JavaScript playground. Write, run, break things and try again. All inside your browser.</p>
        <a class="btn" href="code-lab.html">Open the lab {icon("terminal")}</a>
        <div class="tool-art" aria-hidden="true">{icon("code")}</div>
      </article>
    </div>
  </div>
</section>

<section class="section section-tight">
  <div class="container">
    <div class="mascot-banner">
      {mascot_svg("mascot-banner-robot")}
      <div>
        <h2>Hi, I'm Byte.</h2>
        <p>I will be your coding buddy. I make mistakes too — that is how I learned to build things. Ready to make something brilliant?</p>
      </div>
      <a class="btn btn-primary" href="how-to-learn.html">How to learn {icon("arrow")}</a>
    </div>
  </div>
</section>"""


def languages_page_body():
    grouped = []
    for category_key in CATEGORY_ORDER:
        category = CATEGORIES[category_key]
        items = languages_by_category(category_key)
        cards = "".join(language_card(lang) for lang in items)
        grouped.append(f"""<section class="category-section" data-category="{category_key}" id="{category_key}">
  <div class="category-heading">
    <div>
      <span class="eyebrow"><span class="dot"></span>{esc(category["label"])}</span>
      <h2>{esc(category["title"])}</h2>
      <p class="muted" style="margin:.25rem 0 0">{esc(category["description"])}</p>
    </div>
    <span class="pill">{len(items)} course{"s" if len(items) != 1 else ""}</span>
  </div>
  <div class="language-grid">{cards}</div>
</section>""")

    filters = ['<button class="filter-chip" type="button" data-filter="all" aria-pressed="true">All languages</button>']
    for key in CATEGORY_ORDER:
        filters.append(
            f'<button class="filter-chip" type="button" data-filter="{key}" aria-pressed="false">{esc(CATEGORIES[key]["label"])}</button>'
        )

    return f"""<section class="page-hero page-hero-sun">
  <div class="container">
    <span class="eyebrow"><span class="dot"></span>The complete library</span>
    <h1>Pick a language. Start a tiny adventure.</h1>
    <p>Nine real languages, each with a beginner-friendly course, quick quizzes and a final project. Choose by curiosity, not by fear of getting it wrong.</p>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow"><span class="dot"></span>Choose by goal</span>
        <h2>What do you want to make?</h2>
      </div>
    </div>
    <div class="goal-grid">
      <a class="goal-card" href="web/index.html">
        <span class="goal-icon" aria-hidden="true">{icon("globe")}</span>
        <h3>Websites</h3>
        <p>Start with HTML & CSS</p>
      </a>
      <a class="goal-card" href="csharp/index.html">
        <span class="goal-icon" aria-hidden="true">{icon("play")}</span>
        <h3>Games</h3>
        <p>Start with C# or C++</p>
      </a>
      <a class="goal-card" href="sql/index.html">
        <span class="goal-icon" aria-hidden="true">{icon("book")}</span>
        <h3>Data & answers</h3>
        <p>Start with SQL</p>
      </a>
      <a class="goal-card" href="python/index.html">
        <span class="goal-icon" aria-hidden="true">{icon("sparkle")}</span>
        <h3>Everything else</h3>
        <p>Start with Python</p>
      </a>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow"><span class="dot"></span>Browse the library</span>
        <h2>All courses, grouped by mood</h2>
      </div>
    </div>
    <div class="chip-row" role="group" aria-label="Filter languages" style="margin-bottom:1.2rem">
      {"".join(filters)}
    </div>
    {"".join(grouped)}
    <div class="tip-banner" style="margin-top:2rem">
      <span class="tip-badge" aria-hidden="true">?</span>
      <div>
        <h3>Not sure where to begin?</h3>
        <p>Python is the friendliest place to start if you want the core ideas of coding. HTML & CSS is best if you want to see a visual result immediately. SQL is best if you love puzzles and data.</p>
      </div>
    </div>
  </div>
</section>"""


def glossary_page_body():
    from content.site_content import GLOSSARY

    groups = {}
    for term, definition in GLOSSARY:
        letter = term[0].upper()
        groups.setdefault(letter, []).append((term, definition))

    letters = sorted(groups.keys())
    letter_links = "".join(f'<a href="#letter-{letter}" aria-label="Jump to {letter}">{letter}</a>' for letter in letters)
    sections = []
    for letter in letters:
        cards = "".join(
            f'<article class="term-card"><h3>{esc(term)}</h3><p>{esc(definition)}</p></article>'
            for term, definition in groups[letter]
        )
        sections.append(
            f'<section class="glossary-group" id="letter-{letter}" data-letter="{letter}">'
            f'<h2 class="glossary-letter">{letter}</h2><div class="term-grid">{cards}</div></section>'
        )

    return f"""<section class="page-hero page-hero-mint">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">Glossary</span></nav>
    <span class="eyebrow"><span class="dot"></span>Plain-English reference</span>
    <h1>The coding glossary</h1>
    <p>Confusing word? Look it up here. Every definition is written for humans, not encyclopedias.</p>
  </div>
</section>

<section class="section-tight">
  <div class="container-narrow">
    <div class="glossary-toolbar">
      <label class="sr-only" for="glossarySearch">Search the glossary</label>
      <input class="glossary-search" id="glossarySearch" type="search" placeholder="Search a term, such as variable or loop…" data-glossary-search autocomplete="off">
      <span class="pill" data-glossary-count>{len(GLOSSARY)} terms</span>
    </div>
    <nav class="letter-nav" aria-label="Glossary letters">{letter_links}</nav>
    {"".join(sections)}
    <div class="glossary-empty" data-glossary-empty hidden>
      <strong>No matching terms.</strong>
      <p>Try a shorter word, or browse the letters above.</p>
    </div>
  </div>
</section>"""


def about_page_body():
    return f"""<section class="page-hero page-hero-grape">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">About</span></nav>
    <span class="eyebrow"><span class="dot"></span>Our story</span>
    <h1>Every kid deserves a friendly first taste of code.</h1>
    <p>jSchools is a free, static learning site built around one belief: curiosity is the only prerequisite for programming.</p>
  </div>
</section>

<section class="section-tight">
  <div class="container container-narrow">
    <div class="hub-section">
      <h2>Why jSchools exists</h2>
      <p class="lead">Programming can feel like a secret club with an invisible password. We wanted to build the opposite: a bright, welcoming place where a nine-year-old can read a real language, see real code, and make something work.</p>
      <p>Real languages matter. Tutorials that hide everything behind drag-and-drop blocks can be fun, but they do not show you what developers actually type. Here you will meet Python, JavaScript, C, C++, C#, Java, SQL, COBOL and the web's own HTML & CSS.</p>
      <div class="callout callout-idea">
        <span class="callout-title">Our big idea</span>
        <p>Start small. Explain clearly. Let mistakes be clues. Finish with something you can show someone.</p>
      </div>
    </div>

    <div class="values-grid">
      <article class="value-card">
        <h3>Clear beats clever</h3>
        <p>Plain words, everyday analogies and code you can actually read. No mystery walls of symbols.</p>
      </article>
      <article class="value-card">
        <h3>Free, private, simple</h3>
        <p>No accounts, ads or tracking. Progress is stored only in your own browser with localStorage.</p>
      </article>
      <article class="value-card">
        <h3>Real skills, gently</h3>
        <p>We teach the same foundations used in real projects, one small step at a time.</p>
      </article>
    </div>

    <div class="hub-section" style="margin-top:2.5rem">
      <h2>What jSchools is — and isn't</h2>
      <table class="lang-picker-table">
        <tr><th>It is</th><th>It is not</th></tr>
        <tr><td>A friendly first course in every listed language.</td><td>A complete computer-science degree.</td></tr>
        <tr><td>A place to read, try and quiz yourself.</td><td>A replacement for a teacher or a real coding club.</td></tr>
        <tr><td>Free, static and built without tracking.</td><td>A social network or child-data-collecting app.</td></tr>
        <tr><td>A starting point for projects you make your own.</td><td>A promise that one course makes you an expert.</td></tr>
      </table>
    </div>

    <div class="hub-section">
      <h2>Questions grown-ups ask</h2>
      <div class="faq-list">
        <details class="faq-item">
          <summary>Is jSchools safe for kids?</summary>
          <div><p>The site is fully static. There are no accounts, ads, comments, uploads, analytics or third-party tracking scripts. Progress and Code Lab experiments are stored only in the browser using localStorage. Fonts load from Google Fonts; all lesson content works without them.</p></div>
        </details>
        <details class="faq-item">
          <summary>Do we need to install anything?</summary>
          <div><p>No. HTML, CSS and the Code Lab run in the browser. Python, JavaScript, C, C++, C#, Java, SQL and COBOL courses include notes on free tools, but you can begin by reading the code and using an online editor if one is available.</p></div>
        </details>
        <details class="faq-item">
          <summary>What age is it for?</summary>
          <div><p>The writing aims at roughly ages 9–14, with a little support from an adult for installing compilers or databases. Older beginners are very welcome too; nobody audits your age at the door.</p></div>
        </details>
        <details class="faq-item">
          <summary>Why include older languages such as COBOL and C?</summary>
          <div><p>Because they still matter. C underpins operating systems and embedded devices, while COBOL still powers banks and governments. Learning a little of each gives a truer picture of the computing world — and some excellent history.</p></div>
        </details>
      </div>
    </div>

    <div class="tip-banner">
      <span class="tip-badge" aria-hidden="true">♥</span>
      <div>
        <h3>Made for curious minds</h3>
        <p>If you build something with jSchools, change it, break it, improve it. That is what it is for.</p>
      </div>
    </div>

    <div style="display:flex;flex-wrap:wrap;gap:.7rem;margin-top:1.5rem">
      <a class="btn btn-primary" href="languages.html">Browse languages {icon("arrow")}</a>
      <a class="btn" href="how-to-learn.html">How to learn</a>
    </div>
  </div>
</section>"""


def not_found_page_body():
    return f"""<section class="not-found">
  <div class="container not-found-inner">
    <span class="not-found-code">404</span>
    <h1>This page went exploring.</h1>
    <p>The link might be old, or the address might have a tiny typo. Byte checked the whole lab and could not find it.</p>
    <div class="not-found-actions">
      <a class="btn btn-primary" href="index.html">Back to home</a>
      <a class="btn" href="languages.html">Browse languages {icon("arrow")}</a>
    </div>
  </div>
</section>"""
