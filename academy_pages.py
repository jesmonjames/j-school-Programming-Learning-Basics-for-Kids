"""Guides and interactive tool pages."""

import json
from html import escape as h

from render import esc, icon
from content.site_content import QUIZ_QUESTIONS


def how_to_learn_page_body():
    return f"""<section class="page-hero page-hero-mint">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">How to learn</span></nav>
    <span class="eyebrow"><span class="dot"></span>A gentle field guide</span>
    <h1>You don't need to be a genius. You need to be curious.</h1>
    <p>Learning to code is less like memorising a dictionary and more like learning to ride a bike: small wobbles, quick wins, and a lot of trying again.</p>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow"><span class="dot"></span>Start here</span>
        <h2>The jSchools way</h2>
      </div>
    </div>
    <div class="guide-grid">
      <article class="guide-card guide-card-sun">
        <h3>1. Read the big idea</h3>
        <p>Every lesson starts with an analogy. A variable is a labelled box; a loop is a repeat button. Get the picture before worrying about punctuation.</p>
      </article>
      <article class="guide-card guide-card-mint">
        <h3>2. Trace the code</h3>
        <p>Read each example from top to bottom. Say what each line does out loud. You do not need to type everything at first; understanding comes from following the flow.</p>
      </article>
      <article class="guide-card guide-card-grape">
        <h3>3. Change one thing</h3>
        <p>After each example, change a value or a message and predict what will happen. Run it. Being wrong is a clue, not a failure.</p>
      </article>
      <article class="guide-card guide-card-coral">
        <h3>4. Take the quiz</h3>
        <p>The quiz is not an exam. It is a mirror. If an explanation surprises you, go back and reread that tiny section with fresh eyes.</p>
      </article>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow"><span class="dot"></span>Choose a starting point</span>
        <h2>Which language should I learn first?</h2>
        <p>There is no perfect answer. The best first language is the one that keeps you curious.</p>
      </div>
    </div>
    <div class="data-table-wrap">
      <table class="lang-picker-table">
        <thead><tr><th>If you want to…</th><th>Try…</th><th>Why it clicks</th></tr></thead>
        <tbody>
          <tr><td>See quick results and learn core ideas</td><td><a href="python/index.html">Python</a></td><td>Readable syntax and very little ceremony.</td></tr>
          <tr><td>Make a website or interactive page</td><td><a href="web/index.html">HTML &amp; CSS</a>, then <a href="javascript/index.html">JavaScript</a></td><td>Instant visual feedback in the browser.</td></tr>
          <tr><td>Build games</td><td><a href="csharp/index.html">C#</a> or <a href="cpp/index.html">C++</a></td><td>C# powers Unity; C++ powers high-performance engines.</td></tr>
          <tr><td>Explore data and answer questions</td><td><a href="sql/index.html">SQL</a></td><td>Queries read like clear requests and return useful answers.</td></tr>
          <tr><td>Understand how computers work</td><td><a href="c/index.html">C</a></td><td>Small, fast and close to the hardware.</td></tr>
          <tr><td>Peek into computing history</td><td><a href="cobol/index.html">COBOL</a></td><td>English-like code still running the business world.</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container container-narrow">
    <span class="eyebrow"><span class="dot"></span>A tiny routine</span>
    <h2>The 15-minute magic rule</h2>
    <p class="lead">Little and often beats one enormous cramming session. Here is a routine that fits around homework, clubs and snacks.</p>
    <ol class="step-list">
      <li><strong>2 minutes — review.</strong> Open your last lesson and remember one idea. No pressure.</li>
      <li><strong>6 minutes — learn.</strong> Read half a lesson slowly. Trace the example code with your finger.</li>
      <li><strong>5 minutes — play.</strong> Change one thing in the example and predict the result. Run it if you can.</li>
      <li><strong>2 minutes — finish.</strong> Do the quiz, mark the lesson complete, and write down one word you want to remember.</li>
    </ol>

    <div class="tip-banner" style="margin-top:1.5rem">
      <span class="tip-badge" aria-hidden="true">★</span>
      <div>
        <h3>Make a mistake on purpose</h3>
        <p>Once code works, change a semicolon or a bracket and run it again. Seeing what an error looks like makes the next real error much less scary.</p>
      </div>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="section-head">
      <div>
        <span class="eyebrow"><span class="dot"></span>Debugging</span>
        <h2>When your code breaks</h2>
      </div>
    </div>
    <div class="guide-grid">
      <article class="guide-card">
        <h3>Read the message</h3>
        <p>Error messages are clues, not criticism. Look for the file name and line number. The first error is often the real one; later ones can be dominoes falling after it.</p>
      </article>
      <article class="guide-card">
        <h3>Find the last thing that worked</h3>
        <p>Run a smaller version. Comment out recent lines. Change one thing at a time until the broken piece becomes obvious.</p>
      </article>
      <article class="guide-card">
        <h3>Check the tiny details</h3>
        <p>Quotes, brackets, semicolons, capital letters and indentation cause an enormous share of beginner bugs. Slow down and compare your code with the example.</p>
      </article>
      <article class="guide-card">
        <h3>Ask a useful question</h3>
        <p>Instead of "it doesn't work", collect three facts: what you expected, what happened, and the exact error. That information makes help much easier.</p>
      </article>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container container-narrow">
    <span class="eyebrow"><span class="dot"></span>For grown-ups</span>
    <h2>How to support a young coder</h2>
    <div class="guide-stack">
      <div class="tip-banner">
        <span class="tip-badge" aria-hidden="true">✓</span>
        <div>
          <h3>Be the curious audience, not the examiner</h3>
          <p>Ask "what did you make?" and "what was tricky?" rather than grading the code. Explaining a project out loud is powerful learning.</p>
        </div>
      </div>
      <div class="guide-grid">
        <article class="guide-card">
          <h3>Make the setup low-stakes</h3>
          <p>You do not need to install nine languages. Begin with Python or the browser-based Code Lab. Add a compiler or database only when a specific course needs it.</p>
        </article>
        <article class="guide-card">
          <h3>Celebrate small finishes</h3>
          <p>A finished tiny project is more valuable than an ambitious unfinished one. Show it, use it, improve one thing, then stop.</p>
        </article>
      </div>
    </div>
    <div class="faq-list" style="margin-top:1.5rem">
      <details class="faq-item">
        <summary>How long should a child spend on one lesson?</summary>
        <div><p>About 10–20 minutes including the quiz and challenge. If focus fades, stop at the end of a section and come back later. The progress is saved for you.</p></div>
      </details>
      <details class="faq-item">
        <summary>Do they need maths to start?</summary>
        <div><p>Basic number sense is plenty. Programming uses comparison, counting and patterns far more than advanced arithmetic. Confidence grows through use.</p></div>
      </details>
      <details class="faq-item">
        <summary>What if they want to jump between languages?</summary>
        <div><p>Let them. Curiosity is doing the hard work. The fundamentals repeat across courses, so hopping around often strengthens the ideas rather than wasting time.</p></div>
      </details>
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:.7rem;margin-top:1.5rem">
      <a class="btn btn-primary" href="languages.html">Pick a language {icon("arrow")}</a>
      <a class="btn" href="code-lab.html">Try the Code Lab</a>
    </div>
  </div>
</section>"""


def quiz_zone_page_body():
    quiz_json = json.dumps(QUIZ_QUESTIONS, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section class="page-hero page-hero-sky">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">Quiz Zone</span></nav>
    <span class="eyebrow"><span class="dot"></span>Brain boost</span>
    <h1>The mixed-up coding quiz.</h1>
    <p>Twelve questions. Nine languages. One friendly challenge. Pick an answer, learn from the explanation, and see how many you can get right.</p>
  </div>
</section>

<section class="section-tight">
  <div class="container quiz-arena">
    <div class="quiz-game" data-quiz-zone>
      <div class="quiz-game-head">
        <span data-quiz-count>Question 1 of {len(QUIZ_QUESTIONS)}</span>
        <span class="quiz-score" data-quiz-score>Score 0</span>
      </div>
      <div class="quiz-progress-wrap">
        <div class="progress-track"><div class="progress-fill" data-quiz-progress></div></div>
      </div>
      <div data-quiz-body></div>
    </div>
    <p style="margin-top:1rem;color:var(--muted);font-size:.86rem;text-align:center">Your score is just for fun. Nothing is saved or sent anywhere.</p>

    <div class="tool-grid" style="margin-top:2.5rem">
      <article class="tool-card tool-card-quiz" style="min-height:210px">
        <h2>Learn it first</h2>
        <p>Every quiz question links back to a real idea. If one surprised you, dive into a course and explore it properly.</p>
        <a class="btn" href="languages.html">Browse courses {icon("arrow")}</a>
      </article>
      <article class="tool-card tool-card-lab" style="min-height:210px">
        <h2>Build something</h2>
        <p>Quizzes strengthen memory. Projects build fluency. Open the Code Lab and make a page of your own.</p>
        <a class="btn" href="code-lab.html">Open Code Lab {icon("terminal")}</a>
      </article>
    </div>
  </div>
</section>

<script type="application/json" id="quizZoneData">{quiz_json}</script>"""


LAB_HTML_DEFAULT = """<main class="card">
  <span class="badge">jSchools Code Lab</span>
  <h1>My Dream Pet</h1>
  <p id="pet">A tiny dragon who loves pizza.</p>
  <button id="magic" type="button">Add sparkle</button>
</main>"""

LAB_CSS_DEFAULT = """body {
  margin: 0;
  min-height: 100vh;
  display: grid;
  place-items: center;
  background: #fff8ec;
  font-family: Arial, sans-serif;
  color: #20264d;
}

.card {
  max-width: 360px;
  margin: 20px;
  padding: 30px;
  border: 3px solid #20264d;
  border-radius: 24px;
  background: #fffdf8;
  box-shadow: 8px 8px 0 #20264d;
  text-align: center;
}

.badge {
  display: inline-block;
  padding: 4px 10px;
  border: 2px solid #20264d;
  border-radius: 999px;
  background: #ffd447;
  font-size: 12px;
  font-weight: bold;
}

h1 {
  color: #ff6f61;
  margin: 18px 0 6px;
}

#pet {
  font-size: 18px;
  min-height: 50px;
}

button {
  padding: 10px 18px;
  border: 2px solid #20264d;
  border-radius: 999px;
  background: #32c6a4;
  font-size: 16px;
  font-weight: bold;
  cursor: pointer;
  box-shadow: 3px 3px 0 #20264d;
}

button:hover {
  background: #ffd447;
}"""

LAB_JS_DEFAULT = """const button = document.querySelector("#magic");
const pet = document.querySelector("#pet");
let sparkles = 0;

button.addEventListener("click", () => {
  sparkles++;
  if (sparkles === 1) {
    pet.textContent = "A tiny dragon who loves pizza ✨";
    console.log("First sparkle!");
  } else {
    pet.textContent = "Sparkle level: " + sparkles + "!";
    console.log("Sparkle level", sparkles);
  }
});"""


def code_lab_page_body():
    return f"""<section class="page-hero page-hero-grape">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">Code Lab</span></nav>
    <span class="eyebrow"><span class="dot"></span>Live playground</span>
    <h1>Your ideas. Right in the browser.</h1>
    <p>Write HTML, CSS and JavaScript, then press Run. The preview updates instantly, and console messages appear below it. Everything stays in your browser.</p>
    <span class="lab-hero-note">{icon("lock")} Nothing is uploaded or shared</span>
  </div>
</section>

<section class="lab-wrap">
  <div class="container">
    <div class="lab-toolbar">
      <div class="lab-toolbar-left">
        <span class="lab-status" data-lab-status><span class="status-dot"></span><span>Starter code loaded</span></span>
      </div>
      <div class="lab-toolbar-right">
        <button class="btn btn-sm" type="button" data-lab-reset>Reset starter</button>
        <button class="btn btn-primary btn-sm" type="button" data-lab-run>{icon("play")} Run code <span style="font-weight:700;font-size:.72rem;opacity:.7">Ctrl ↵</span></button>
      </div>
    </div>

    <div class="lab-grid">
      <div class="lab-panel editor-panel">
        <div class="lab-panel-head">
          <span class="lab-panel-title">{icon("code")} Editor</span>
          <div class="lab-tabs" role="tablist" aria-label="Editor files">
            <button class="editor-tab" type="button" role="tab" id="tab-html" aria-selected="true" aria-controls="pane-html" data-editor-tab="html">HTML</button>
            <button class="editor-tab" type="button" role="tab" id="tab-css" aria-selected="false" aria-controls="pane-css" tabindex="-1" data-editor-tab="css">CSS</button>
            <button class="editor-tab" type="button" role="tab" id="tab-js" aria-selected="false" aria-controls="pane-js" tabindex="-1" data-editor-tab="js">JS</button>
          </div>
        </div>
        <div class="editor-pane" id="pane-html" role="tabpanel" aria-labelledby="tab-html" data-editor-pane="html">
          <label class="sr-only" for="labHtml">HTML code</label>
          <textarea class="code-editor" id="labHtml" wrap="off" spellcheck="false">{h(LAB_HTML_DEFAULT)}</textarea>
        </div>
        <div class="editor-pane" id="pane-css" role="tabpanel" aria-labelledby="tab-css" data-editor-pane="css" hidden>
          <label class="sr-only" for="labCss">CSS code</label>
          <textarea class="code-editor" id="labCss" wrap="off" spellcheck="false">{h(LAB_CSS_DEFAULT)}</textarea>
        </div>
        <div class="editor-pane" id="pane-js" role="tabpanel" aria-labelledby="tab-js" data-editor-pane="js" hidden>
          <label class="sr-only" for="labJs">JavaScript code</label>
          <textarea class="code-editor" id="labJs" wrap="off" spellcheck="false">{h(LAB_JS_DEFAULT)}</textarea>
        </div>
      </div>

      <div class="lab-panel preview-panel">
        <div class="lab-panel-head">
          <span class="lab-panel-title">{icon("globe")} Live preview</span>
          <span class="pill pill-mint" style="font-size:.65rem">auto-updates</span>
        </div>
        <iframe id="labPreview" title="Live preview of your code" sandbox="allow-scripts"></iframe>
        <div class="lab-console">
          <div class="lab-console-bar">
            <span>Console</span>
            <button class="console-clear" type="button" data-console-clear>Clear</button>
          </div>
          <pre class="console-output" id="labConsoleOutput" aria-live="polite"></pre>
        </div>
      </div>
    </div>

    <h2 class="sr-only">Code Lab tips</h2>
    <div class="lab-tips">
      <div class="lab-tip"><strong>Start with the HTML tab</strong>Change the heading or the pet's description. Then run and watch the preview.</div>
      <div class="lab-tip"><strong>Use console.log()</strong>Print messages from JavaScript into the Console panel to see what your code is doing.</div>
      <div class="lab-tip"><strong>Your work is saved</strong>Changes are stored in this browser automatically. Reset restores the starter project.</div>
    </div>

    <div class="tip-banner" style="margin-top:1.8rem">
      <span class="tip-badge" aria-hidden="true">★</span>
      <div>
        <h3>No frameworks needed</h3>
        <p>Everything here is plain HTML, CSS and JavaScript. That is the same foundation used by every website on the internet. Break it, fix it, make it yours.</p>
      </div>
    </div>
  </div>
</section>"""
