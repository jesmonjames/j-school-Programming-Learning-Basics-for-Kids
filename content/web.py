"""HTML & CSS course content (custom lesson set)."""

from .kit import (
    lead, h2, p, ul, steps, checklist, idea, tip, warn, fun, challenge,
    code, table, preview, q, lesson,
)

HELLO_CODE = """<!DOCTYPE html>
<html lang="en">
  <head>
    <title>My First Page</title>
  </head>
  <body>
    <h1>Hello, world!</h1>
    <p>I built this page myself.</p>
  </body>
</html>"""

LANGUAGE = {
    "slug": "web",
    "name": "HTML & CSS",
    "monogram": "</>",
    "code_label": "HTML",
    "category": "starters",
    "accent": "#d9532f",
    "soft": "#ffe9e1",
    "tagline": "Build and style your own corner of the web.",
    "summary": "HTML gives a page its structure. CSS gives it colour, spacing and personality.",
    "description": "HTML and CSS are the building blocks of every website. HTML is a markup language: it labels content as headings, paragraphs, links and pictures. CSS is a stylesheet language: it decides how that content looks. Together they turn plain words into a real web page.",
    "age": "9+",
    "file_ext": ".html",
    "setup_label": "A browser and any text editor",
    "superpower": "web pages, portfolios, fan sites and visual design",
    "used_for": [
        "Building personal websites and portfolios.",
        "Designing fan pages, blogs and landing pages.",
        "Creating the structure that JavaScript brings to life.",
        "Learning design, accessibility and layout skills.",
    ],
    "why": [
        "No install needed — every browser can show your work.",
        "You see the result of each change immediately.",
        "It is the foundation of every website you visit.",
    ],
    "fun_fact": "The first website went live in 1991. It was a simple page of text and links, and it is still online today — a reminder that the web began with exactly these two ingredients.",
    "hello": {
        "code": HELLO_CODE,
        "output": "A page with the heading “Hello, world!” and a short sentence.",
    },
    "setup": "You do not need to install anything. Open a text editor, write your HTML, save the file with a .html ending, and double-click it to open the page in your browser.",
    "setup_steps": [
        "Open Notepad, TextEdit, VS Code or any text editor.",
        "Create a new file called index.html.",
        "Type the example and save it.",
        "Double-click the file to open it in a browser.",
    ],
    "lessons": [
        lesson(
            "intro",
            "Welcome",
            "What makes a website?",
            "Meet HTML, CSS and JavaScript and see how they work together.",
            "Understand the three ingredients of a web page and what each one does.",
            [
                lead("Every website you have ever visited is built from a small set of ingredients. The two biggest are HTML and CSS."),
                idea("A page is like a poster", "HTML decides what is on the poster: the title, words, links and pictures. CSS decides how it looks: colours, fonts, spacing and layout. JavaScript adds interactions, like a button that does something."),
                h2("Three jobs, one team"),
                table(
                    ["Ingredient", "Job", "Example"],
                    [
                        ("HTML", "Structure and meaning", "A heading, paragraph or link"),
                        ("CSS", "Style and layout", "Larger text, colours, spacing"),
                        ("JavaScript", "Behaviour", "A click opens a menu"),
                    ],
                ),
                p("This course focuses on HTML and CSS. HTML is a markup language rather than a programming language because it describes content instead of giving the computer steps to calculate."),
                h2("Your first web page"),
                code("HTML", HELLO_CODE, None, "hello · HTML"),
                preview(
                    """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>body{font-family:system-ui,sans-serif;color:#20264d;background:#fff8ec;padding:22px;}h1{color:#d9532f;margin:0 0 6px;}p{margin:0;}</style></head><body><h1>Hello, world!</h1><p>I built this page myself.</p></body></html>""",
                    "What the browser shows",
                    190,
                ),
                tip("View source", "Every website can show you its HTML. Right-click a page and choose View Page Source — you are reading the web's recipe book."),
                challenge("Go on a tag hunt", "Visit a website you like and try to spot three headings, one link and one image in the page source."),
            ],
            [
                q("What job does HTML do?", ["Describes the structure and meaning of content", "Chooses the colours and spacing", "Stores a database", "Runs the website server"], 0, "HTML labels content: headings, paragraphs, lists, links and images."),
                q("What job does CSS do?", ["Styles and lays out the page", "Downloads files from a server", "Creates the content itself", "Replaces the browser"], 0, "CSS decides how the HTML content looks, including colour, type, spacing and layout."),
            ],
        ),
        lesson(
            "html-basics",
            "HTML basics",
            "Tags, elements and your first page",
            "Learn the skeleton every HTML page uses.",
            "Write a complete HTML document with headings, paragraphs and correct nesting.",
            [
                lead("HTML is written with tags. A tag is a label, surrounded by angle brackets, that tells the browser what a piece of content means."),
                idea("Open, fill, close", "Most tags come in pairs: an opening tag and a closing tag. The content goes between them. Together, the tags and content make an element."),
                h2("The page skeleton"),
                code(
                    "HTML",
                    """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <title>My Awesome Page</title>
  </head>
  <body>
    <h1>Welcome to my page</h1>
    <p>This is a paragraph about me.</p>
    <h2>Things I love</h2>
    <p>Building things, solving puzzles and pizza.</p>
  </body>
</html>""",
                    None,
                    "a complete HTML document",
                ),
                preview(
                    """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>body{font-family:system-ui,sans-serif;color:#20264d;background:#fffdf8;padding:22px;line-height:1.5;}h1{color:#d9532f;margin:0 0 6px;}h2{color:#20264d;margin:18px 0 4px;}p{margin:0;}</style></head><body><h1>Welcome to my page</h1><p>This is a paragraph about me.</p><h2>Things I love</h2><p>Building things, solving puzzles and pizza.</p></body></html>""",
                    "What the browser shows",
                    240,
                ),
                h2("What the pieces mean"),
                ul([
                    "<code>&lt;!DOCTYPE html&gt;</code> tells the browser this is a modern HTML page.",
                    "<code>&lt;html lang=\"en\"&gt;</code> wraps everything and says the language is English.",
                    "<code>&lt;head&gt;</code> holds information about the page, such as its title.",
                    "<code>&lt;body&gt;</code> holds everything visitors can see.",
                    "<code>&lt;h1&gt;</code> is the main heading. <code>&lt;p&gt;</code> is a paragraph.",
                ]),
                warn("Close tags in the right order", "If you open a tag inside another element, close it before closing the outer element. Overlapping tags create a confusing tangle."),
                tip("Indent to show structure", "Indenting nested elements by two spaces makes the page's family tree easy to read. The browser does not need the spaces, but humans do."),
                challenge("Make it about you", "Change the heading, paragraph and section title. Add one more paragraph about your favourite hobby."),
            ],
            [
                q("Which part of a page is visible to visitors?", ["The body", "The title", "The head", "The doctype"], 0, "The <code>&lt;body&gt;</code> contains the visible content. The head contains information about the page."),
                q("Why are tags usually paired?", ["The closing tag marks where an element's content ends", "Browsers only understand repeated tags", "It makes the file longer", "Every tag must appear twice for safety"], 0, "A closing tag marks the end of an element so the browser knows which content belongs inside it."),
            ],
        ),
        lesson(
            "text-links-images",
            "Text & links",
            "Text, links and pictures",
            "Make words interesting and connect pages together.",
            "Use emphasis, links and accessible images correctly.",
            [
                lead("The web is a web because pages link to other pages. Links are the threads that connect everything together."),
                idea("A link is a doorway", "An anchor tag turns words or an image into a doorway to another URL. The href attribute tells the browser where the doorway leads."),
                h2("A page with a link and an image"),
                code(
                    "HTML",
                    """<h1>My Robot Page</h1>

<p>My robot is called <strong>Byte</strong>.
   It is <em>very</em> friendly.</p>

<p>
  Visit the
  <a href="https://developer.mozilla.org">web docs</a>
  to learn more.
</p>

<img src="byte.png" alt="A friendly green robot waving">
""",
                    None,
                    "text, a link and an image",
                ),
                p("The <code>strong</code> tag marks important text, while <code>em</code> adds emphasis. The <code>a</code> tag makes a link. The <code>href</code> is its destination."),
                h2("Alt text matters"),
                p("The <code>alt</code> attribute describes an image for people who cannot see it. Screen readers use it, and browsers show it if the image fails to load. Good alt text is specific: 'A green robot waving' is useful; 'image' is not."),
                warn("Do not use images as text", "Text inside an image cannot be selected, searched or read by screen readers. Use real HTML text and style it instead."),
                tip("Links need useful words", "Write 'read the robot guide' instead of 'click here'. The link text should make sense when read on its own."),
                challenge("Build a link trail", "Add three links to websites you enjoy. Give each link a short, clear description above it."),
            ],
            [
                q("Which attribute tells a link where to go?", ["href", "src", "alt", "link"], 0, "The <code>href</code> attribute holds the destination URL for an anchor element."),
                q("Why does an image need alt text?", ["It describes the image for screen readers and when the image fails to load", "It makes the image load faster", "It changes the image colour", "It makes the image clickable"], 0, "Alt text is an accessibility feature. It provides a text description of visual content."),
            ],
        ),
        lesson(
            "lists-tables",
            "Lists & tables",
            "Lists and tables",
            "Organise information into clear groups and rows.",
            "Use unordered lists, ordered lists and simple data tables.",
            [
                lead("Some information belongs in a list. Some belongs in a table with rows and columns. Choosing the right structure makes a page easier to understand."),
                idea("Structure is meaning", "An ordered list tells the reader that order matters. A table says that values relate across rows and columns. The right element communicates before any styling is added."),
                h2("Two kinds of list"),
                code(
                    "HTML",
                    """<h2>Packing list</h2>
<ul>
  <li>Notebook</li>
  <li>Pencils</li>
  <li>Water bottle</li>
</ul>

<h2>How to build a robot</h2>
<ol>
  <li>Collect the parts.</li>
  <li>Follow the instructions.</li>
  <li>Test and improve.</li>
</ol>""",
                    None,
                    "unordered and ordered lists",
                ),
                preview(
                    """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>body{font-family:system-ui,sans-serif;color:#20264d;background:#fffdf8;padding:20px;}h2{color:#d9532f;margin:0 0 6px;font-size:1.1rem;}ul,ol{margin:0 0 18px 20px;padding:0;line-height:1.7;}li::marker{color:#d9532f;font-weight:700;}</style></head><body><h2>Packing list</h2><ul><li>Notebook</li><li>Pencils</li><li>Water bottle</li></ul><h2>How to build a robot</h2><ol><li>Collect the parts.</li><li>Follow the instructions.</li><li>Test and improve.</li></ol></body></html>""",
                    "What the browser shows",
                    270,
                ),
                h2("A simple table"),
                code(
                    "HTML",
                    """<table>
  <tr>
    <th>Planet</th>
    <th>Moons</th>
  </tr>
  <tr>
    <td>Earth</td>
    <td>1</td>
  </tr>
  <tr>
    <td>Mars</td>
    <td>2</td>
  </tr>
</table>""",
                    None,
                    "a table with two columns",
                ),
                p("<code>tr</code> creates a table row, <code>th</code> creates a heading cell, and <code>td</code> creates a normal data cell. Never use tables just to position parts of a page; use CSS layout for that."),
                warn("Tables are for data", "A table is the right tool for information that belongs in a grid. It is the wrong tool for arranging a whole page. Modern layouts use CSS."),
                tip("Caption your table", "A <code>&lt;caption&gt;</code> just inside the table gives it a clear title and helps everyone understand what the data represents."),
                challenge("Make a top-three table", "Create a table with columns for rank, game and score. Add three rows of your favourite games."),
            ],
            [
                q("Which element creates a numbered list?", ["<ol>", "<ul>", "<li>", "<table>"], 0, "<code>&lt;ol&gt;</code> is an ordered list. The browser numbers each item automatically."),
                q("Which tag creates a table heading cell?", ["<th>", "<td>", "<tr>", "<thead>"], 0, "<code>&lt;th&gt;</code> is a table header cell. It is bold and semantically marks the column or row heading."),
            ],
        ),
        lesson(
            "css-basics",
            "CSS basics",
            "Paint your page with CSS",
            "Add colour, type and personality with stylesheets.",
            "Write CSS rules that select elements and change their appearance.",
            [
                lead("HTML gives the page its bones. CSS adds the clothes, colours and confidence. A few CSS rules can transform a plain page."),
                idea("Selector + declarations", "A CSS rule picks elements with a selector, then lists declarations inside curly braces. Each declaration is a property and a value, such as color: orange."),
                h2("Your first stylesheet"),
                code(
                    "HTML",
                    """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Styled Page</title>
  <style>
    body {
      background: #fff8ec;
      color: #20264d;
      font-family: Arial, sans-serif;
    }

    h1 {
      color: #d9532f;
    }

    p {
      font-size: 18px;
    }
  </style>
</head>
<body>
  <h1>My Styled Page</h1>
  <p>CSS makes ideas feel real.</p>
</body>
</html>""",
                    None,
                    "a page with a stylesheet",
                ),
                preview(
                    """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>body{background:#fff8ec;color:#20264d;font-family:Arial,sans-serif;padding:22px;}h1{color:#d9532f;margin:0 0 6px;}p{font-size:18px;margin:0;}</style></head><body><h1>My Styled Page</h1><p>CSS makes ideas feel real.</p></body></html>""",
                    "What the browser shows",
                    190,
                ),
                h2("The anatomy of a rule"),
                ul([
                    "<code>h1</code> is the selector — it chooses which elements to style.",
                    "<code>color: #d9532f;</code> is a declaration. <code>color</code> is the property and the hex code is the value.",
                    "The semicolon ends each declaration. The curly braces wrap all declarations for that selector.",
                ]),
                p("You can put CSS in a <code>&lt;style&gt;</code> element for small experiments. For bigger projects, keep it in a separate file such as <code>style.css</code> and link it with <code>&lt;link rel=\"stylesheet\" href=\"style.css\"&gt;</code>."),
                warn("CSS can be quiet about mistakes", "A misspelled property is often ignored without a visible error. If a style does nothing, check the spelling and the semicolon first."),
                tip("Use a colour picker", "Hex colours look like #d9532f. Many editors have a built-in colour picker, and browser DevTools show colours you can click and adjust."),
                challenge("Pick a palette", "Choose three colours that feel like you. Apply one to the background, one to headings and one to text."),
            ],
            [
                q("What does the selector do in a CSS rule?", ["Chooses which elements the rule styles", "Sets the colour", "Closes the stylesheet", "Downloads a font"], 0, "The selector comes before the curly braces and targets specific elements."),
                q("Which declaration makes text orange?", ["color: orange;", "text: orange;", "font-colour: orange;", "orange: color;"], 0, "The <code>color</code> property sets text colour. American spelling is used in CSS, so it is <code>color</code>, not <code>colour</code>."),
            ],
        ),
        lesson(
            "box-model",
            "Box model",
            "The CSS box model",
            "Understand the space around every element.",
            "Use padding, borders, margin and border-radius to build tidy cards.",
            [
                lead("Every element on a web page is a box, even when it looks like a circle. Understanding the box model gives you control over space."),
                idea("Four layers of space", "Content sits in the middle. Padding is the cushion inside the box. The border is the edge. Margin is the space outside that pushes other boxes away."),
                h2("Build a friendly card"),
                code(
                    "HTML",
                    """<div class="card">
  <h2>Mission Control</h2>
  <p>Today's mission: build something brilliant.</p>
</div>

<style>
  .card {
    max-width: 360px;
    margin: 30px auto;
    padding: 24px;
    border: 3px solid #20264d;
    border-radius: 18px;
    background: #fff5ce;
    box-shadow: 6px 6px 0 #20264d;
  }
</style>""",
                    None,
                    "a card built with the box model",
                ),
                preview(
                    """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>body{font-family:system-ui,sans-serif;padding:26px;background:#fff8ec;color:#20264d;}.card{max-width:360px;margin:10px auto;padding:24px;border:3px solid #20264d;border-radius:18px;background:#fff5ce;box-shadow:6px 6px 0 #20264d;}.card h2{margin:0 0 6px;color:#d9532f;}.card p{margin:0;}</style></head><body><div class="card"><h2>Mission Control</h2><p>Today's mission: build something brilliant.</p></div></body></html>""",
                    "What the browser shows",
                    240,
                ),
                h2("Spacing at a glance"),
                table(
                    ["Property", "What it controls"],
                    [
                        ("padding", "Space inside the border, around the content."),
                        ("border", "The visible edge of the box."),
                        ("margin", "Space outside the border, between boxes."),
                        ("box-shadow", "A shadow that can make a card pop."),
                    ],
                ),
                warn("Big numbers add up", "Padding and borders can make an element wider than you expect. The <code>box-sizing: border-box</code> rule makes width include padding and border, which is often easier to manage."),
                tip("Start with spacing", "If a design feels crowded, adjust padding and margin before adding more colours or effects. Space is a design superpower."),
                challenge("Make a badge", "Create a circular badge with a number inside. Use equal width and height, a border-radius of 50%, and centre the number."),
            ],
            [
                q("Which property adds space inside an element's border?", ["padding", "margin", "border-radius", "outline"], 0, "Padding is the space between the content and the inner edge of the border."),
                q("Which property pushes other elements away from the outside of a box?", ["margin", "padding", "width", "border"], 0, "Margin is the space outside the border. It separates the element from its neighbours."),
            ],
        ),
        lesson(
            "layout-responsive",
            "Layout",
            "Flexbox & responsive design",
            "Build layouts that work on phones and laptops.",
            "Use flexbox for rows and columns, and media queries for small screens.",
            [
                lead("A page that looks great on a laptop can be a squeeze on a phone. Responsive design means building one page that adapts to different screen sizes."),
                idea("Flexible shelves", "Flexbox arranges items along a line, like books on a shelf. You can control how they spread out, wrap onto new rows and line up."),
                h2("A responsive card row"),
                code(
                    "HTML",
                    """<section class="cards">
  <article class="card">
    <h2>Starter</h2>
    <p>Begin with a spark of curiosity.</p>
  </article>
  <article class="card">
    <h2>Builder</h2>
    <p>Make small projects and learn fast.</p>
  </article>
  <article class="card">
    <h2>Sharer</h2>
    <p>Show a friend what you created.</p>
  </article>
</section>

<style>
  .cards {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
    padding: 20px;
  }

  .card {
    flex: 1 1 190px;
    padding: 18px;
    border: 2px solid #20264d;
    border-radius: 14px;
    background: #fff5ce;
  }

  @media (max-width: 520px) {
    .card {
      flex-basis: 100%;
    }
  }
</style>""",
                    None,
                    "a flexbox layout with a media query",
                ),
                preview(
                    """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>body{font-family:system-ui,sans-serif;margin:0;background:#fff8ec;color:#20264d;}.cards{display:flex;flex-wrap:wrap;gap:16px;padding:20px;}.card{flex:1 1 190px;padding:18px;border:2px solid #20264d;border-radius:14px;background:#fff5ce;}.card h2{margin:0 0 4px;color:#d9532f;font-size:1.15rem;}.card p{margin:0;font-size:.9rem;}@media(max-width:520px){.card{flex-basis:100%;}}</style></head><body><section class="cards"><article class="card"><h2>Starter</h2><p>Begin with a spark of curiosity.</p></article><article class="card"><h2>Builder</h2><p>Make small projects and learn fast.</p></article><article class="card"><h2>Sharer</h2><p>Show a friend what you created.</p></article></section></body></html>""",
                    "What the browser shows — resize the window!",
                    270,
                ),
                h2("The key ideas"),
                ul([
                    "<code>display: flex</code> turns the container into a flex layout.",
                    "<code>gap</code> adds space between items without extra margins.",
                    "<code>flex-wrap: wrap</code> lets cards flow onto the next row when space runs out.",
                    "<code>@media</code> applies extra rules only when the screen matches a condition.",
                ]),
                warn("Test at different sizes", "Your browser window can be resized, and DevTools has device modes. Always check your layout narrow and wide, not just on your own screen."),
                tip("Design mobile-friendly text too", "Keep body text around 16px or larger, and make buttons easy to tap. Responsive design is not only about layout."),
                challenge("Add a fourth card", "Add another card to the row. Does it wrap neatly? Change the gap and see how the layout responds."),
            ],
            [
                q("Which property makes a container use flexbox?", ["display: flex", "flex: row", "layout: flex", "position: flex"], 0, "<code>display: flex</code> activates flex layout for the container's children."),
                q("What does a media query do?", ["Applies CSS only when conditions such as screen width are met", "Downloads media files", "Creates a new web page", "Changes HTML tags"], 0, "Media queries let one stylesheet adapt to different screen sizes and preferences."),
            ],
        ),
        lesson(
            "project",
            "Project",
            "Project: My Fan Page",
            "Build a colourful, responsive page about something you love.",
            "Combine HTML structure, CSS styling and flexbox into one finished web page.",
            [
                lead("Time to build a real page from scratch. Choose a topic you genuinely love: a game, an animal, a band, a sport or a made-up world."),
                idea("Start with the skeleton", "Write the HTML structure first, then style it. Designing the content before the paint keeps the page clear and accessible."),
                h2("Your mission"),
                checklist([
                    "A main heading with the name of your fan topic.",
                    "An introduction paragraph explaining why you love it.",
                    "A list of at least three favourite things.",
                    "At least two cards or sections with different content.",
                    "A colour palette of two or three colours plus readable text.",
                    "A layout that still works when the browser window is narrow.",
                ]),
                h2("Starter page"),
                code(
                    "HTML",
                    """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My Robot Fan Page</title>
  <style>
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      background: #eef8ff;
      color: #20264d;
    }

    header {
      padding: 32px 20px;
      text-align: center;
      background: #62b6ff;
      border-bottom: 3px solid #20264d;
    }

    h1 { margin: 0; }

    main {
      max-width: 800px;
      margin: 0 auto;
      padding: 24px 20px;
    }

    .cards {
      display: flex;
      flex-wrap: wrap;
      gap: 16px;
    }

    .card {
      flex: 1 1 200px;
      padding: 18px;
      border: 2px solid #20264d;
      border-radius: 16px;
      background: white;
    }

    footer {
      padding: 16px;
      text-align: center;
      background: #20264d;
      color: white;
    }
  </style>
</head>
<body>
  <header>
    <h1>Robot Realm</h1>
    <p>My fan page for friendly machines.</p>
  </header>

  <main>
    <h2>Why I love robots</h2>
    <p>They turn imagination into engineering.</p>

    <h2>Favourite things</h2>
    <ul>
      <li>Robot pets</li>
      <li>Space rovers</li>
      <li>Drawing robots</li>
    </ul>

    <div class="cards">
      <section class="card">
        <h3>Dream robot</h3>
        <p>A helper that tidies my desk.</p>
      </section>
      <section class="card">
        <h3>Robot fact</h3>
        <p>The word robot comes from a Czech play.</p>
      </section>
    </div>
  </main>

  <footer>
    <p>Made by a curious coder.</p>
  </footer>
</body>
</html>""",
                    None,
                    "robot fan page",
                ),
                preview(
                    """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;font-family:Arial,sans-serif;background:#eef8ff;color:#20264d;}header{padding:28px 20px;text-align:center;background:#62b6ff;border-bottom:3px solid #20264d;}h1{margin:0;font-size:1.7rem;}header p{margin:4px 0 0;}main{max-width:800px;margin:0 auto;padding:20px;}h2{font-size:1.15rem;margin:18px 0 4px;}p{line-height:1.5;}ul{margin:0 0 16px;padding-left:22px;line-height:1.6;}.cards{display:flex;flex-wrap:wrap;gap:16px;}.card{flex:1 1 200px;padding:16px;border:2px solid #20264d;border-radius:14px;background:#fff;}.card h3{margin:0 0 4px;}.card p{margin:0;font-size:.9rem;}footer{padding:14px;text-align:center;background:#20264d;color:#fff;}footer p{margin:0;font-size:.85rem;}</style></head><body><header><h1>Robot Realm</h1><p>My fan page for friendly machines.</p></header><main><h2>Why I love robots</h2><p>They turn imagination into engineering.</p><h2>Favourite things</h2><ul><li>Robot pets</li><li>Space rovers</li><li>Drawing robots</li></ul><div class="cards"><section class="card"><h3>Dream robot</h3><p>A helper that tidies my desk.</p></section><section class="card"><h3>Robot fact</h3><p>The word robot comes from a Czech play.</p></section></div></main><footer><p>Made by a curious coder.</p></footer></body></html>""",
                    "Your finished page could look like this",
                    360,
                ),
                warn("Do not copy blindly", "The starter page is a model, not a rule. Change the words, colours and layout until it feels like your own creation."),
                challenge("Share it", "Open your page in the browser and show someone. Ask them what they notice first, then improve that part."),
                fun("You did it!", "You can now structure a page with HTML, style it with CSS, build a responsive layout with flexbox and publish a complete project."),
            ],
            [
                q("Which order makes the most sense when building a page?", ["Content structure, then style, then test on different sizes", "Colours first, and never write HTML", "Copy a whole website and change nothing", "Add every CSS effect before adding content"], 0, "Start with accessible HTML structure, then apply visual style, then test and improve."),
                q("What helps a page work well on a phone?", ["A viewport meta tag and responsive CSS", "Hiding all the content", "Using only images for text", "Making every font tiny"], 0, "The viewport meta tag tells mobile browsers how to scale the page, and media queries/flexbox adapt the layout."),
            ],
            minutes=9,
        ),
    ],
}
