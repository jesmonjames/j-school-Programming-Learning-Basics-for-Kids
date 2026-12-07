"""Python course content."""

from .kit import code, idea, p, q, table, tip, ul, warn

LANGUAGE = {
    "slug": "python",
    "name": "Python",
    "monogram": "Py",
    "code_label": "Python",
    "category": "starters",
    "accent": "#2f6fde",
    "soft": "#e8f1ff",
    "tagline": "The friendly first language.",
    "summary": "Python reads almost like English and is used for games, AI, robots and space missions.",
    "description": "Python is famous for being clear and beginner-friendly. You write fewer punctuation marks than in many languages, so the ideas stand out. It is used by scientists, game makers, web developers and AI researchers — sometimes all in the same day.",
    "age": "9+",
    "setup_label": "Python 3 (or an online editor)",
    "superpower": "quick scripts, AI, data and learning the core ideas of code",
    "used_for": [
        "Building games with libraries such as Pygame.",
        "Exploring data and making charts.",
        "Creating AI and machine-learning experiments.",
        "Writing small tools that automate boring jobs.",
    ],
    "why": [
        "Readable code that looks close to plain English.",
        "A huge library of ready-made tools.",
        "Great for everything from first scripts to serious science.",
    ],
    "fun_fact": "NASA uses Python for scientific work, and the rover images you see online pass through Python-powered tools. Not bad for a language named after a comedy group!",
    "hello": {
        "code": 'print("Hello, world!")',
        "output": "Hello, world!",
    },
    "setup": "You can run Python in an online editor, or install Python 3 from python.org. On Windows, Python often comes with IDLE, a simple editor with a Run button.",
    "setup_steps": [
        "Open Python IDLE, VS Code with the Python extension, or an online Python editor.",
        "Create a new file called hello.py.",
        "Type the program exactly as shown, then run it.",
    ],
    "run_note": "Press the Run button in your editor, or run `python hello.py` in a terminal. Python reads the file from top to bottom and prints the greeting.",
    "start_explain": "`print()` is a function that sends text to the screen. The text inside the quotes is called a string. The parentheses hold the information the function needs.",
    "start_extra": p("Python ignores comments, which start with a <code>#</code>. Coders use comments to leave friendly notes for themselves and other humans. The computer does not run them."),
    "start_warn": "Python uses indentation (spaces at the start of a line) to group code. One extra or missing space can change what the program does, so keep lines lined up neatly.",
    "file_ext": ".py",
    "variables": {
        "code": """name = "Maya"
age = 11
height = 1.42
likes_python = True

print("Hi,", name)
print("Age:", age)
print("Height:", height)
print("Likes Python?", likes_python)""",
        "output": """Hi, Maya
Age: 11
Height: 1.42
Likes Python? True""",
        "types": [
            ("str", 'name = "Maya"', "Text, including letters and symbols."),
            ("int", "age = 11", "A whole number."),
            ("float", "height = 1.42", "A number with a decimal point."),
            ("bool", "likes_python = True", "True or False."),
        ],
        "note": p("Python works out the type from the value you give it. You can check with <code>type(age)</code>, which returns <code>&lt;class 'int'&gt;</code>."),
        "warn": "Variable names are case-sensitive: <code>score</code> and <code>Score</code> are different boxes. Names cannot start with a number or contain spaces.",
        "tip": "Try an f-string: <code>print(f\"{name} is {age} years old.\")</code> lets you slot variables straight into text.",
        "quiz": q(
            "Which variable name is allowed in Python?",
            ["player_score", "1player", "player score", "player-score"],
            0,
            "Names may use letters, numbers and underscores, but cannot start with a number or contain spaces or hyphens.",
        ),
    },
    "decisions": {
        "code": """temperature = 31

if temperature > 30:
    print("Pool time!")
else:
    print("Game time!")""",
        "output": "Pool time!",
        "explain": "The condition <code>temperature &gt; 30</code> is True, so the first block runs. If it were False, Python would skip to the <code>else</code> block instead.",
        "warn": "In Python, use one <code>=</code> for assignment and two <code>==</code> for comparison. <code>age = 10</code> stores a value; <code>age == 10</code> asks a question.",
        "tip": "Use <code>elif</code> for extra choices: <code>if</code>, <code>elif</code>, <code>else</code>. Only the first matching branch runs.",
        "quiz": q(
            "What does this print?",
            ["Gold star!", "Great job!", "Keep practising!", "Nothing"],
            0,
            "With <code>score = 95</code>, the first condition is true, so only the Gold star message runs.",
        ),
    },
    "loops": {
        "code": """for lap in range(1, 4):
    print("Lap", lap)""",
        "output": """Lap 1
Lap 2
Lap 3""",
        "explain": "<code>range(1, 4)</code> produces 1, 2 and 3. The stop value is not included. <code>lap</code> takes each value in turn, and the indented line runs once for each one.",
        "warn": "A <code>while</code> loop repeats as long as its condition is true. If nothing inside the loop changes the condition, it can run forever.",
        "tip": "Use <code>for</code> when you know how many repeats you need, and <code>while</code> when you are waiting for something to change.",
        "quiz": q(
            "How many lines does this loop print?",
            ["3", "4", "1", "5"],
            0,
            "<code>range(1, 4)</code> gives 1, 2 and 3 — three values. The 4 is the stopping point, not an included value.",
        ),
    },
    "functions": {
        "code": """def greet(name):
    message = "Hello, " + name + "!"
    return message

print(greet("Sam"))
print(greet("Ada"))""",
        "output": """Hello, Sam!
Hello, Ada!""",
        "explain": "<code>def</code> creates the function. <code>name</code> is a parameter — a placeholder for information you pass in. <code>return</code> sends the finished message back to the line that called the function.",
        "warn": "The code inside a function does not run until you call the function by name. Defining a recipe is not the same as cooking it.",
        "tip": "Functions should usually do one clear job. If you can describe it in a short sentence, you are on the right track.",
        "quiz": q(
            "What is printed by <code>print(greet(\"Ada\"))</code>?",
            ["Hello, Ada!", "Hello, Sam!", "greet", "An error"],
            0,
            "The value \"Ada\" is passed into the parameter <code>name</code>, so the returned message greets Ada.",
        ),
    },
    "collections": {
        "collections_title": "Lists & dictionaries",
        "collections_nav": "Lists",
        "code": """scores = [90, 85, 100, 72]
scores.append(88)

print(scores[0])
print(len(scores))

pet = {"name": "Pixel", "kind": "robot dog"}
print(pet["name"])""",
        "output": """90
5
Pixel""",
        "explain": "A list keeps items in order, starting at index 0. <code>append()</code> adds an item to the end. A dictionary stores labelled values instead: here, the key <code>\"name\"</code> points to the value <code>\"Pixel\"</code>.",
        "warn": "Trying to read <code>scores[10]</code> when the list is shorter raises an IndexError. Lists grow and shrink, so use <code>len(scores)</code> when you need the size.",
        "tip": "You can loop through a list directly with <code>for score in scores:</code>. No indexes needed.",
        "quiz": q(
            "What is the value of <code>scores[0]</code>?",
            ["90", "85", "100", "88"],
            0,
            "Python lists start counting at 0, so index 0 is the first item: 90.",
        ),
    },
    "project": {
        "title": "Project: Score Tracker",
        "summary": "Build a score tracker that finds the best score and average.",
        "goal": "Combine lists, loops, functions and decisions in one small program.",
        "brief": "You are the scorekeeper for a tiny arcade. Build a program that stores four scores, finds the best one, and calculates the average.",
        "steps": [
            "Create a list called scores with four numbers.",
            "Write a function called average that adds the scores and divides by how many there are.",
            "Loop through the scores to find the best one.",
            "Print the best score and average, then add a decision that celebrates a high average.",
        ],
        "code": """scores = [9, 8, 10, 10]

def average(numbers):
    return sum(numbers) / len(numbers)

best = scores[0]
for score in scores:
    if score > best:
        best = score

avg = average(scores)
print("Best score:", best)
print("Average:", round(avg, 2))

if avg >= 9:
    print("Superstar status!")
else:
    print("Keep practising!")""",
        "output": """Best score: 10
Average: 9.25
Superstar status!""",
        "explain": "The function packages the average calculation. The loop compares each score with the current best. The final <code>if</code> turns a number into a useful message. Small pieces, working together.",
        "extras": [
            "Ask a friend for four new scores and update the list.",
            "Print a star for every point above 8.",
            "Add a function that returns the lowest score too.",
        ],
        "code_title": "score tracker",
    },
}
