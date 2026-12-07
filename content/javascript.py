"""JavaScript course content."""

from .kit import p, q, table, ul

LANGUAGE = {
    "slug": "javascript",
    "name": "JavaScript",
    "monogram": "JS",
    "code_label": "JavaScript",
    "category": "starters",
    "accent": "#b8860b",
    "soft": "#fff4bf",
    "tagline": "The language that makes web pages come alive.",
    "summary": "JavaScript adds clicks, animations and clever behaviour to websites — and runs games and apps too.",
    "description": "Every time a web page responds to a click, updates a score or pops up a menu, JavaScript is usually doing the work. It runs inside your browser and on servers, so one language can power both the front and back of an app.",
    "age": "9+",
    "setup_label": "Any browser (and Node.js for files)",
    "superpower": "interactive websites, games and app logic",
    "used_for": [
        "Making buttons, menus and games react to clicks.",
        "Updating a web page without reloading it.",
        "Building mobile and desktop apps with extra tools.",
        "Talking to servers and fetching live data.",
    ],
    "why": [
        "It runs in every modern browser with no install needed.",
        "You can see the results of your code instantly.",
        "It is the doorway to building real websites and apps.",
    ],
    "fun_fact": "JavaScript was created in 1995 in just ten days. Today it is one of the most-used languages on the planet, proving that first drafts can grow into something enormous.",
    "hello": {
        "code": 'console.log("Hello, world!");',
        "output": "Hello, world!",
    },
    "setup": "The quickest start is your browser's developer console. Open DevTools with F12 (or right-click and choose Inspect), then click the Console tab. For files, install Node.js and run `node hello.js`.",
    "setup_steps": [
        "Open a browser and press F12 to show DevTools.",
        "Go to the Console tab.",
        "Type console.log(\"Hello, world!\"); and press Enter.",
    ],
    "run_note": "In the browser console, press Enter and the greeting appears immediately below your line. In a file, save it as hello.js and run `node hello.js`.",
    "start_explain": "<code>console.log()</code> asks the console to print something. The message in quotes is a string. JavaScript uses semicolons at the end of many statements, though it can often cope without them.",
    "start_extra": p("Comments start with <code>//</code> and run to the end of the line. They are notes for humans, not instructions for the computer."),
    "start_warn": "JavaScript is case-sensitive. <code>console.log</code> works, but <code>Console.log</code> does not. Copy the capital letters exactly while you are learning.",
    "file_ext": ".js",
    "variables": {
        "code": """let name = "Maya";
let age = 11;
const height = 1.42;
let likesCoding = true;

console.log("Hi, " + name);
console.log(`Age: ${age}`);
console.log("Likes coding?", likesCoding);""",
        "output": """Hi, Maya
Age: 11
Likes coding? true""",
        "types": [
            ("string", '"Maya"', "Text inside quotes."),
            ("number", "11 or 1.42", "Whole numbers and decimals."),
            ("boolean", "true / false", "A yes-or-no value."),
            ("object", '{"name": "Pixel"}', "A bundle of labelled values."),
        ],
        "note": p("Use <code>let</code> when a value may change, and <code>const</code> when it should stay fixed. Old code often uses <code>var</code>, but <code>let</code> and <code>const</code> are the modern choices."),
        "warn": "A <code>const</code> variable cannot be reassigned. If you try, JavaScript stops with an error. Choose <code>let</code> when the value needs to change.",
        "tip": "Template literals use backticks: <code>`Hi, ${name}`</code>. They let you drop variables into text without lots of plus signs.",
        "quiz": q(
            "Which line creates a value that can be changed later?",
            ["let score = 10;", "const score = 10;", "fixed score = 10;", "score == 10;"],
            0,
            "<code>let</code> creates a variable that can be reassigned. <code>const</code> locks the value to that name.",
        ),
    },
    "decisions": {
        "code": """let score = 85;

if (score >= 90) {
  console.log("Gold star!");
} else if (score >= 80) {
  console.log("Great job!");
} else {
  console.log("Keep practising!");
}""",
        "output": "Great job!",
        "explain": "JavaScript checks the conditions from top to bottom. 85 is not 90 or more, but it is 80 or more, so the middle message runs and the rest is skipped.",
        "warn": "Prefer <code>===</code> over <code>==</code>. The triple equals checks both value and type, which avoids strange surprises such as a string matching a number.",
        "tip": "Combine conditions with <code>&amp;&amp;</code> (both must be true) and <code>||</code> (at least one must be true).",
        "quiz": q(
            "Which operator checks value and type exactly?",
            ["===", "==", "=", "=>"],
            0,
            "The triple equals is the strict equality operator. It avoids automatic type conversions that can cause bugs.",
        ),
    },
    "loops": {
        "code": """for (let lap = 1; lap <= 3; lap++) {
  console.log("Lap " + lap);
}""",
        "output": """Lap 1
Lap 2
Lap 3""",
        "explain": "The loop starts with <code>lap = 1</code>. Before each repeat it checks <code>lap &lt;= 3</code>, and after each repeat it adds one with <code>lap++</code>. When the check fails, the loop stops.",
        "warn": "Make sure the loop can eventually stop. If the condition never becomes false, the page or program may freeze in an infinite loop.",
        "tip": "When you only need to visit every item in a collection, <code>for...of</code> is often clearer than a counting loop.",
        "quiz": q(
            "How many times does this loop run?",
            ["3", "4", "1", "0"],
            0,
            "It runs for lap values 1, 2 and 3. At 4 the condition is false, so the loop stops.",
        ),
    },
    "functions": {
        "code": """function greet(name) {
  return "Hello, " + name + "!";
}

const cheer = (name) => name + " can code!";

console.log(greet("Sam"));
console.log(cheer("Ada"));""",
        "output": """Hello, Sam!
Ada can code!""",
        "explain": "Both a traditional function and an arrow function can do the same job. The parameter <code>name</code> receives a value, and <code>return</code> sends the result back to the caller.",
        "warn": "Forgetting <code>return</code> means the function gives back <code>undefined</code> even if it printed something useful inside.",
        "tip": "Arrow functions are compact for short jobs. Use a named traditional function when the code inside is long or needs careful explanation.",
        "quiz": q(
            "What does <code>cheer(\"Ada\")</code> return?",
            ["Ada can code!", "Hello, Ada!", "undefined", "cheer"],
            0,
            "The arrow function joins the name with the text \" can code!\" and returns the new string.",
        ),
    },
    "collections": {
        "collections_title": "Arrays & objects",
        "collections_nav": "Arrays",
        "code": """let scores = [90, 85, 100];
scores.push(88);

console.log(scores[0]);
console.log(scores.length);

let pet = { name: "Pixel", kind: "robot dog" };
console.log(pet.name);""",
        "output": """90
4
Pixel""",
        "explain": "An array keeps an ordered list of values, starting at index 0. <code>push()</code> adds to the end. An object stores named properties, accessed with a dot or square brackets.",
        "warn": "An array's last index is <code>length - 1</code>. Reading an index that does not exist gives <code>undefined</code> rather than a helpful error.",
        "tip": "Arrays have powerful helpers such as <code>map</code>, <code>filter</code> and <code>forEach</code>. You will meet them once loops feel comfortable.",
        "quiz": q(
            "What is the value of <code>scores[0]</code>?",
            ["90", "85", "100", "88"],
            0,
            "Arrays start counting at 0. The first value is 90, the second is 85, and so on.",
        ),
    },
    "project": {
        "title": "Project: Mood Mixer",
        "summary": "Build a clickable web page that mixes up your mood.",
        "goal": "Combine arrays, functions, events and page updates in a tiny interactive app.",
        "brief": "Your challenge is to build a page with a button. Every click picks a new phrase from an array and writes it on the page. It is small, silly and very satisfying.",
        "steps": [
            "Create a paragraph with the id message and a button with the id mix.",
            "Store three or more mood phrases in an array.",
            "Write a function that chooses a phrase and puts it into the paragraph.",
            "Attach the function to the button's click event, then test it in the browser.",
        ],
        "code": """<!DOCTYPE html>
<html>
<head>
  <title>Mood Mixer</title>
</head>
<body>
  <h1>Mood Mixer</h1>
  <p id="message">Press the button!</p>
  <button id="mix">Mix my mood</button>

  <script>
    const moods = [
      "ready to build something",
      "full of wild ideas",
      "super curious today"
    ];
    let count = 0;
    const message = document.getElementById("message");
    const button = document.getElementById("mix");

    button.addEventListener("click", function () {
      message.textContent = "Today I feel " + moods[count % moods.length] + "!";
      count++;
    });
  </script>
</body>
</html>""",
        "output": "Today I feel full of wild ideas!",
        "explain": "The array holds the phrases. The click listener waits for the button, then updates the paragraph. <code>count % moods.length</code> keeps the number in range, so the phrases loop forever without going out of bounds.",
        "extras": [
            "Add three more mood phrases.",
            "Change the page colours with CSS.",
            "Add a second button that resets the mood.",
        ],
        "code_title": "mood mixer",
    },
}
