# jSchools

**Big code adventures for curious kids.**

jSchools is a free, kid-friendly programming site for roughly ages 9–14. It teaches real languages in short, readable lessons with quizzes, projects and a browser-based code playground. Everything is plain HTML, CSS and JavaScript — no frameworks, no build tools for the browser, no accounts and no tracking.

**Live site:** <https://jschool-one.vercel.app/>

## What's included

- **9 courses / 72 lessons**
  - Easy Starts: Python, JavaScript, HTML & CSS
  - Game & App Makers: C++, C#, Java
  - Data & Business: SQL, COBOL
  - Close to the Machine: C
- An eight-lesson foundation course per language (custom curricula for HTML & CSS, SQL and COBOL)
- Per-lesson quizzes with explained answers
- A mixed **Quiz Zone** with 12 questions
- A live **Code Lab** for HTML, CSS and JavaScript
- A searchable **coding glossary**
- How-to-learn guide, about page and a friendly 404 page
- Progress and XP stored only in the visitor's browser
- Responsive layout, keyboard-friendly navigation and reduced-motion support

## Preview the site

No build step is needed to use the finished site. To serve it locally:

```powershell
cd j-school-Programming-Learning-Basics-for-Kids
python -m http.server 8000
```

Then open <http://localhost:8000>.

You can also double-click `index.html` to browse from disk. Relative paths make every page and the Code Lab work from `file://`; a local server is simply more convenient.

## Rebuilding the HTML

The site is generated from the Python content files in this folder. Python 3.10+ is the only requirement; no third-party packages are used.

```powershell
cd j-school-Programming-Learning-Basics-for-Kids
python build.py
```

The build creates:

- `index.html`, `languages.html`, `how-to-learn.html`, `quiz-zone.html`, `code-lab.html`, `glossary.html`, `about.html`, `404.html`
- one `<language>/index.html` hub for each course
- 72 `<language>/<lesson>.html` lesson pages
- `assets/search-index.js` for the client-side search

## Project layout

```text
jschools/
├─ build.py              # Main build orchestrator
├─ render.py             # Page shell, header/footer, highlighter, blocks, quizzes
├─ course_pages.py       # Course hub and lesson page templates
├─ info_pages.py         # Home, languages, glossary, about, 404
├─ academy_pages.py      # How to learn, Quiz Zone, Code Lab
├─ content/
│  ├─ __init__.py        # Combines courses and categories
│  ├─ kit.py             # Small helpers for content blocks
│  ├─ course.py          # Shared eight-lesson foundation curriculum
│  ├─ python.py … c.py   # Per-language metadata and custom lessons
│  └─ site_content.py    # Glossary terms and Quiz Zone questions
├─ assets/
│  ├─ base.css           # Tokens, resets, shared primitives
│  ├─ site.css           # Global site, header, cards, footer
│  ├─ learn.css          # Lessons, quizzes, lab, reference pages
│  ├─ app.js             # Navigation, progress, search, quizzes, glossary
│  ├─ lab.js             # Code Lab editor and sandboxed preview
│  └─ favicon.svg
└─ <course>/<lesson>.html  # Generated pages
```

## Editing content

- **Course metadata and custom lessons** live in the per-language files under `content/`.
- **The shared foundation course** for Python, JavaScript, C++, C#, Java and C is assembled by `content/course.py` from each language's `variables`, `decisions`, `loops`, `functions`, `collections` and `project` data.
- **Content blocks** are built with the helpers in `content/kit.py`: `lead`, `h2`, `p`, `ul`, `steps`, `code`, `table`, `preview`, `idea`, `tip`, `warn`, `fun`, `challenge` and `quiz`.
- **Site-wide reference content** (glossary and mixed quiz) lives in `content/site_content.py`.
- After any content change, run `python build.py` again.

To add a language, add its metadata and eight lessons in a new `content/<name>.py` module, register it in `content/__init__.py`, then rebuild. The header, footer, language library, search index and progress tracking pick it up automatically.

## Notes for grown-ups

- All progress is stored locally under the `localStorage` keys `jschools-progress-v1` and `jschools-lab-code-v1`. Nothing is sent to a server.
- The site has no accounts, ads, comments, uploads or analytics.
- Google Fonts are loaded for the display typefaces. If the network is unavailable, the site falls back to system fonts and all content still works.
- The Code Lab preview runs in a sandboxed iframe. Code executes only in the visitor's browser.
- The static 404 page is `404.html`; point your host's not-found handler at it if you deploy the site.

## Design

Warm paper colours, offset shadows, hand-drawn borders and Byte the robot mascot. Built with the "Baloo 2" and "Nunito" typefaces, custom inline SVG icons, and a great deal of affection for tiny first programs.
