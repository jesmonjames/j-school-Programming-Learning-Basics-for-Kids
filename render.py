"""HTML rendering helpers for the jSchools static site builder."""

import html
import re

SITE_NAME = "jSchools"
SITE_TAGLINE = "Big code adventures for curious kids."

KEYWORDS = {
    "python": "and as assert break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield async await".split(),
    "javascript": "let const var function return if else for while do break continue class new true false null undefined typeof instanceof switch case default try catch finally throw async await import export from of in this void delete".split(),
    "c": "#include int void char float double long short signed unsigned if else for while do switch case break continue return sizeof struct typedef enum static const extern malloc free printf scanf".split(),
    "cpp": "#include int void char float double long short signed unsigned bool string if else for while do switch case break continue return sizeof struct class public private protected virtual new delete const static namespace using cout cin endl vector".split(),
    "csharp": "using namespace class public private protected static void int string double float decimal bool char var if else for foreach while do switch case break continue return new true false null async await task void".split(),
    "java": "public private protected class static void int long double float boolean char String if else for while do switch case break continue return new true false null final import package extends implements interface try catch finally throw throws".split(),
    "sql": "SELECT FROM WHERE AND OR NOT INSERT INTO VALUES UPDATE SET DELETE CREATE TABLE ALTER DROP GROUP BY ORDER HAVING LIMIT AS INNER LEFT RIGHT FULL OUTER JOIN ON COUNT SUM AVG MIN MAX ROUND DISTINCT BETWEEN LIKE IN IS NULL ASC DESC PRIMARY KEY FOREIGN REFERENCES".split(),
    "cobol": "IDENTIFICATION DIVISION PROGRAM-ID ENVIRONMENT DATA WORKING-STORAGE PROCEDURE SECTION DISPLAY MOVE COMPUTE ADD SUBTRACT MULTIPLY DIVIDE IF ELSE END-IF THEN PERFORM VARYING FROM BY UNTIL TIMES END-PERFORM STOP RUN VALUE PIC OCCURS TO GIVING ZERO SPACES ACCEPT CALL".split(),
    "html": [],
    "css": "display flex grid none block inline color background border margin padding font-size font-family border-radius gap max-width min-height box-shadow width height flex-wrap center space-between column row absolute relative".split(),
}

TOKEN_COLORS = {
    "comment": "comment",
    "string": "string",
    "keyword": "keyword",
    "number": "number",
    "function": "function",
    "preprocessor": "preprocessor",
    "tag": "tag",
    "attr": "attr",
}

FUNCTION_WORDS = {
    "python": {"print", "range", "len", "sum", "str", "int", "float", "bool", "type", "input", "round", "max", "min", "append"},
    "javascript": {"console", "log", "push", "getElementById", "addEventListener", "querySelector", "map", "filter", "forEach"},
    "c": {"printf", "scanf", "main", "malloc", "free", "strlen"},
    "cpp": {"cout", "cin", "main", "sort", "push_back", "size", "begin", "end"},
    "csharp": {"Console", "WriteLine", "Add", "ReadLine"},
    "java": {"System", "out", "println", "printf", "main", "add", "average"},
    "sql": {"COUNT", "SUM", "AVG", "MIN", "MAX", "ROUND"},
    "cobol": {"DISPLAY", "PERFORM", "COMPUTE", "MOVE"},
    "html": set(),
    "css": set(),
}


def esc(text):
    return html.escape(str(text), quote=True)


def slugify(text):
    plain = re.sub(r"<[^>]+>", "", str(text))
    plain = re.sub(r"[^a-zA-Z0-9]+", "-", plain).strip("-").lower()
    return plain or "section"


def highlight(source, language):
    """A small, dependency-free highlighter for the languages used on the site."""
    lang = language.lower()
    lang = {
        "html": "html",
        "html & css": "html",
        "html + javascript": "html",
        "c++": "cpp",
        "c#": "csharp",
        "javascript": "javascript",
        "python": "python",
        "sql": "sql",
        "cobol": "cobol",
        "css": "css",
        "c": "c",
    }.get(lang, lang)

    if lang == "html":
        pattern = re.compile(
            r"(?P<comment><!--.*?-->)|(?P<tag></?[A-Za-z][^>]*>)",
            re.S,
        )
        return _scan(source, pattern, set(), set(), False)

    parts = []
    comments = {
        "python": r"#[^\n]*",
        "javascript": r"//[^\n]*|/\*.*?\*/",
        "c": r"//[^\n]*|/\*.*?\*/",
        "cpp": r"//[^\n]*|/\*.*?\*/",
        "csharp": r"//[^\n]*|/\*.*?\*/",
        "java": r"//[^\n]*|/\*.*?\*/",
        "sql": r"--[^\n]*|/\*.*?\*/",
        "cobol": r"\*>.*",
        "css": r"/\*.*?\*/",
    }
    if comments.get(lang):
        parts.append("(?P<comment>" + comments[lang] + ")")
    if lang in ("c", "cpp", "csharp"):
        parts.append(r"(?P<preprocessor>^\s*#[^\n]*)")
    parts.append(r"""(?P<string>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')""")
    parts.append(r"(?P<number>\b\d+(?:\.\d+)?\b)")
    words = KEYWORDS.get(lang, [])
    if words:
        # COBOL and SQL keywords are case-insensitive. Handle both via flags below.
        escaped = "|".join(re.escape(word) for word in sorted(words, key=len, reverse=True))
        parts.append(r"(?P<keyword>\b(?:" + escaped + r")\b)")
    parts.append(r"(?P<function>\b[A-Za-z_]\w*(?=\s*\())")
    pattern = re.compile("|".join(parts), re.S | re.I if lang in ("sql", "cobol") else re.S)
    return _scan(source, pattern, set(w.lower() for w in words), set(), False)


def _scan(source, pattern, keywords, attrs, _unused):
    out = []
    pos = 0
    for match in pattern.finditer(source):
        if match.start() > pos:
            out.append(esc(source[pos:match.start()]))
        group = match.lastgroup or ""
        text = match.group(0)
        color = TOKEN_COLORS.get(group)
        if color:
            out.append('<span class="tok-' + color + '">' + esc(text) + "</span>")
        else:
            out.append(esc(text))
        pos = match.end()
    if pos < len(source):
        out.append(esc(source[pos:]))
    return "".join(out)


def icon(name, cls=""):
    """A tiny hand-drawn icon set."""
    paths = {
        "search": '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/>',
        "star": '<path d="m12 3 2.6 5.5 5.9.8-4.3 4.2 1 5.9-5.2-2.9-5.2 2.9 1-5.9L3.5 9.3l5.9-.8L12 3Z"/>',
        "check": '<path d="m5 12 4.2 4.2L19 6.7"/>',
        "arrow": '<path d="M5 12h13M13 6l6 6-6 6"/>',
        "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.5 2"/>',
        "sparkle": '<path d="m12 3 1.7 5.6L19 10l-5.3 1.4L12 17l-1.7-5.6L5 10l5.3-1.4L12 3Z"/><path d="m19 16 .7 2.3L22 19l-2.3.7L19 22l-.7-2.3L16 19l2.3-.7L19 16Z"/>',
        "play": '<path d="M8 5.5v13l10-6.5-10-6.5Z"/>',
        "code": '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4 10.5 20"/>',
        "bolt": '<path d="M13 2 4.5 14H11l-1 8L19.5 9H13l0-7Z"/>',
        "heart": '<path d="M12 20C5.5 15.5 3 12.3 3 8.8A4.8 4.8 0 0 1 12 6a4.8 4.8 0 0 1 9 2.8c0 3.5-2.5 6.7-9 11.2Z"/>',
        "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H11a2 2 0 0 1 2 2v15a2 2 0 0 0-2-2H6.5A2.5 2.5 0 0 0 4 20.5v-15Z"/><path d="M20 5.5A2.5 2.5 0 0 0 17.5 3H15v17h2.5a2.5 2.5 0 0 1 2.5 2.5v-17Z"/>',
        "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.8 9h16.4M3.8 15h16.4M12 3.5c2.3 2.4 3.4 5.4 3.4 8.5S14.3 18.1 12 20.5C9.7 18.1 8.6 15.1 8.6 12S9.7 5.9 12 3.5Z"/>',
        "lock": '<rect x="5" y="10" width="14" height="10" rx="2.5"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
        "terminal": '<path d="m5 6 5 5-5 5M12 17h7"/>',
    }
    body = paths.get(name, paths["sparkle"])
    return (
        '<svg class="' + cls + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        + body
        + "</svg>"
    )


def mascot_svg(cls="mascot", decorative=True):
    label = "" if decorative else ' role="img" aria-label="Byte, the friendly jSchools robot"'
    return f"""<svg class="{cls}" viewBox="0 0 260 300" fill="none" xmlns="http://www.w3.org/2000/svg"{label}>
  <ellipse cx="130" cy="283" rx="86" ry="12" fill="#20264d" opacity=".16"/>
  <path d="M130 53V33" stroke="#20264d" stroke-width="5" stroke-linecap="round"/>
  <circle cx="130" cy="24" r="12" fill="#FFD447" stroke="#20264d" stroke-width="5"/>
  <path d="M58 181c-19-10-28-27-24-48" stroke="#20264d" stroke-width="5" stroke-linecap="round"/>
  <path d="M202 181c20-11 29-30 24-52" stroke="#20264d" stroke-width="5" stroke-linecap="round"/>
  <circle cx="31" cy="126" r="14" fill="#FFD447" stroke="#20264d" stroke-width="5"/>
  <circle cx="230" cy="118" r="14" fill="#FFD447" stroke="#20264d" stroke-width="5"/>
  <rect x="43" y="61" width="174" height="147" rx="53" fill="#FFFDF8" stroke="#20264d" stroke-width="6"/>
  <path d="M74 183 112 153M186 183l-38-30" stroke="#E4DFD4" stroke-width="4" stroke-linecap="round" opacity=".7"/>
  <circle cx="96" cy="127" r="17" fill="#20264d"/>
  <circle cx="164" cy="127" r="17" fill="#20264d"/>
  <circle cx="101" cy="121" r="5" fill="white"/>
  <circle cx="169" cy="121" r="5" fill="white"/>
  <ellipse cx="77" cy="155" rx="13" ry="8" fill="#FF8FC7"/>
  <ellipse cx="183" cy="155" rx="13" ry="8" fill="#FF8FC7"/>
  <path d="M110 156c12 13 28 13 40 0" stroke="#20264d" stroke-width="5" stroke-linecap="round"/>
  <rect x="63" y="201" width="134" height="76" rx="30" fill="#32C6A4" stroke="#20264d" stroke-width="6"/>
  <rect x="101" y="220" width="58" height="37" rx="10" fill="#FFFDF8" stroke="#20264d" stroke-width="4"/>
  <path d="m130 226 7 13h-14l7-13Z" fill="#FF6F61"/>
  <circle cx="112" cy="271" r="7" fill="#FFD447" stroke="#20264d" stroke-width="4"/>
  <circle cx="148" cy="271" r="7" fill="#FFD447" stroke="#20264d" stroke-width="4"/>
  <path d="M196 209c12-1 20-6 23-15" stroke="#32C6A4" stroke-width="10" stroke-linecap="round"/>
</svg>"""


def spark_svg(cls=""):
    return (
        '<svg class="' + cls + '" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
        '<path d="M12 1.5 14.7 8.4 21.5 11l-6.8 2.6L12 20.5l-2.7-6.9L2.5 11l6.8-2.6L12 1.5Z"/>'
        "</svg>"
    )


SITE_NAV = [
    ("home", "Home", "index.html"),
    ("languages", "Languages", "languages.html"),
    ("learn", "How to learn", "how-to-learn.html"),
    ("quiz", "Quiz Zone", "quiz-zone.html"),
    ("lab", "Code Lab", "code-lab.html"),
]


def brand_markup(root):
    return f"""<a class="brand" href="{root}index.html">
  <span class="brand-mark" aria-hidden="true"></span>
  <span class="brand-word"><span class="j">j</span>Schools</span>
  <span class="sr-only"> home</span>
</a>"""


def nav_markup(root, active):
    links = []
    for key, label, href in SITE_NAV:
        current = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{root}{href}"{current}>{label}</a>')
    return "".join(links)


def mobile_nav_markup(root, active, languages):
    links = []
    for key, label, href in SITE_NAV:
        current = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{root}{href}"{current}>{esc(label)} <span aria-hidden="true">→</span></a>')
    lang_links = "".join(
        f'<a href="{root}{item["slug"]}/index.html">{esc(item["name"])}</a>'
        for item in languages[:6]
    )
    return f"""<div class="nav-backdrop" data-nav-backdrop></div>
<aside class="mobile-nav" id="mobileNav" data-mobile-nav aria-label="Mobile navigation" aria-hidden="true" inert>
  <p class="mobile-nav-label">Explore</p>
  {''.join(links)}
  <p class="mobile-nav-label">Popular courses</p>
  {lang_links}
  <a class="btn btn-primary btn-block" href="{root}languages.html">All languages</a>
</aside>"""


def header_markup(root, active, languages):
    search_icon = icon("search")
    return f"""<header class="site-header">
  <div class="container header-inner">
    {brand_markup(root)}
    <nav class="main-nav" aria-label="Main navigation">
      {nav_markup(root, active)}
    </nav>
    <div class="header-tools">
      <button class="search-trigger" type="button" data-search-open>
        {search_icon}<span class="search-trigger-label">Search</span><kbd>Ctrl K</kbd>
      </button>
      <span class="xp-pill" title="XP earned from completed lessons">
        {icon("star")}<span data-xp-count>0</span>&nbsp;XP
      </span>
      <button class="menu-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="mobileNav" aria-label="Open menu"><span></span></button>
    </div>
  </div>
</header>
{mobile_nav_markup(root, active, languages)}"""


def footer_markup(root, languages):
    by_slug = {item["slug"]: item for item in languages}
    first = ["python", "javascript", "web", "c", "cpp"]
    second = ["csharp", "java", "sql", "cobol"]
    pop = "".join(
        f'<li><a href="{root}{slug}/index.html">{esc(by_slug[slug]["name"])}</a></li>'
        for slug in first
        if slug in by_slug
    )
    more = "".join(
        f'<li><a href="{root}{slug}/index.html">{esc(by_slug[slug]["name"])}</a></li>'
        for slug in second
        if slug in by_slug
    )
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-main">
      <div class="footer-brand">
        {brand_markup(root)}
        <p>Big code adventures for curious kids. Learn real programming languages one tiny, friendly lesson at a time.</p>
        <span class="footer-tag">{icon("star")} Free forever · No sign-up</span>
      </div>
      <div class="footer-column">
        <h3>Popular courses</h3>
        <ul>{pop}</ul>
      </div>
      <div class="footer-column">
        <h3>Explore</h3>
        <ul>
          <li><a href="{root}languages.html">All languages</a></li>
          <li><a href="{root}how-to-learn.html">How to learn</a></li>
          <li><a href="{root}quiz-zone.html">Quiz Zone</a></li>
          <li><a href="{root}code-lab.html">Code Lab</a></li>
          <li><a href="{root}glossary.html">Coding glossary</a></li>
          <li><a href="{root}about.html">About jSchools</a></li>
        </ul>
      </div>
      <div class="footer-column">
        <h3>More courses</h3>
        <ul>{more}</ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© <span data-current-year>2026</span> jSchools. Made for curious minds.</p>
      <p>No cookies. No tracking. Just <span>code</span>.</p>
    </div>
  </div>
</footer>"""


def search_markup(root):
    return f"""<dialog class="search-dialog" id="searchDialog" aria-labelledby="searchTitle">
  <div class="search-box">
    {icon("search")}
    <h2 class="sr-only" id="searchTitle">Search jSchools</h2>
    <input id="searchInput" type="search" placeholder="Search lessons, languages, ideas…" autocomplete="off" spellcheck="false">
    <kbd>Esc</kbd>
    <button class="search-close" type="button" data-search-close aria-label="Close search">×</button>
  </div>
  <div class="search-body">
    <p class="search-hint" id="searchHint">Popular starting points</p>
    <div class="search-results" id="searchResults"></div>
  </div>
</dialog>"""


def page_shell(root, title, description, body, active="", body_class="", page="", extra_scripts="", data_attrs=""):
    nav_languages = getattr(page_shell, "languages", [])
    scripts = f'<script src="{root}assets/app.js" defer></script>'
    if extra_scripts:
        scripts += extra_scripts
    return f"""<!DOCTYPE html>
<html lang="en" data-root="{root}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="theme-color" content="#fff9ee">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="website">
  <link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;600;700;800&family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{root}assets/base.css">
  <link rel="stylesheet" href="{root}assets/site.css">
  <link rel="stylesheet" href="{root}assets/learn.css">
</head>
<body class="page {body_class}" data-page="{esc(page)}"{data_attrs}>
  <a class="skip-link" href="#main">Skip to content</a>
  {header_markup(root, active, nav_languages)}
  <main id="main">
{body}
  </main>
  {footer_markup(root, nav_languages)}
  {search_markup(root)}
  <script src="{root}assets/search-index.js" defer></script>
  {scripts}
</body>
</html>"""


def render_block(block):
    kind = block["type"]
    if kind == "lead":
        return f'<p class="lesson-lead">{block["text"]}</p>'
    if kind == "h2":
        anchor = slugify(block["text"])
        return f'<h2 class="anchor-heading" id="{anchor}">{block["text"]}</h2>'
    if kind == "h3":
        return f'<h3>{block["text"]}</h3>'
    if kind == "p":
        return f'<p>{block["text"]}</p>'
    if kind == "list":
        items = "".join(f"<li>{item}</li>" for item in block["items"])
        return f"<ul>{items}</ul>"
    if kind == "steps":
        items = "".join(f"<li>{item}</li>" for item in block["items"])
        return f'<ol class="step-list">{items}</ol>'
    if kind == "checklist":
        items = "".join(f"<li>{item}</li>" for item in block["items"])
        return f'<ul class="project-checklist">{items}</ul>'
    if kind == "callout":
        callout_kind = block["kind"]
        return (
            f'<div class="callout callout-{callout_kind}">'
            f'<span class="callout-title">{block["title"]}</span>'
            f"<p>{block['text']}</p></div>"
        )
    if kind == "code":
        language = block["language"]
        src = highlight(block["source"], language)
        output = ""
        if block.get("output"):
            output = (
                '<div class="code-output">'
                '<div class="code-output-label">Output</div>'
                f"<pre><code>{esc(block['output'])}</code></pre>"
                "</div>"
            )
        title = block.get("title") or language
        return (
            '<div class="code-card">'
            '<div class="code-card-head">'
            f'<span class="code-label"><span class="code-dots"><span></span><span></span><span></span></span> {esc(title)}</span>'
            '<button class="copy-btn" type="button" data-copy aria-label="Copy code">Copy</button>'
            "</div>"
            f"<pre><code>{src}</code></pre>"
            f"{output}</div>"
        )
    if kind == "table":
        headers = "".join(f"<th>{cell}</th>" for cell in block["headers"])
        rows = "".join(
            "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>"
            for row in block["rows"]
        )
        return (
            '<div class="data-table-wrap"><table class="data-table">'
            f"<thead><tr>{headers}</tr></thead><tbody>{rows}</tbody></table></div>"
        )
    if kind == "preview":
        height = block.get("height", 260)
        return (
            '<div class="live-preview">'
            f'<div class="live-preview-bar">{icon("globe")}<span>{esc(block.get("title", "Live preview"))}</span></div>'
            f'<iframe title="{esc(block.get("title", "Live preview"))}" sandbox="" loading="lazy" '
            f'srcdoc="{esc(block["html"])}" style="height:{height}px"></iframe>'
            "</div>"
        )
    if kind == "raw":
        return block["html"]
    return ""


def render_blocks(blocks):
    return "\n".join(render_block(block) for block in blocks)


def render_quiz(lesson, quiz):
    questions = []
    for index, item in enumerate(quiz):
        name = f"q-{lesson['slug']}-{index + 1}"
        options = []
        for opt_index, option in enumerate(item["options"]):
            option_id = f"{name}-{opt_index}"
            options.append(
                '<label class="quiz-option">'
                f'<input type="radio" name="{name}" id="{option_id}" value="{opt_index}">'
                f"<span>{esc(option)}</span></label>"
            )
        explain = item.get("explain", "")
        questions.append(
            f'<fieldset class="quiz-question" data-correct="{item["answer"]}">'
            f'<legend>{item["question"]}</legend>'
            f'<div class="quiz-options">{"".join(options)}</div>'
            f'<div class="quiz-explain"><strong>Why:</strong> {explain}</div>'
            "</fieldset>"
        )
    return f"""<section class="lesson-quiz" data-lesson-quiz>
  <div class="quiz-heading">
    <span class="quiz-badge" aria-hidden="true">★</span>
    <h2>Quick quiz</h2>
  </div>
  <p class="quiz-intro">A couple of quick questions to check that the ideas have clicked. There is no timer and no penalty — mistakes are useful clues.</p>
  {"".join(questions)}
  <div class="quiz-actions">
    <button class="btn btn-primary quiz-check" type="button">Check answers</button>
    <p class="quiz-result" aria-live="polite"></p>
  </div>
</section>"""
