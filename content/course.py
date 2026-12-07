"""Builds the eight-lesson foundation course shared by text-based languages."""

from .kit import (
    lead, h2, h3, p, ul, steps, checklist, idea, tip, warn, fun, challenge,
    code, table, q, lesson,
)

OTHER_EXTENSIONS = [".py", ".js", ".c", ".cpp", ".cs", ".java", ".go", ".rb"]


def _auto_intro(lang):
    name = lang["name"]
    return [
        q(
            f"Which sentence about {name} is true?",
            [
                f"{name} is a programming language you can learn.",
                f"You must be a maths professor before trying {name}.",
                f"{name} can only be used on weekends.",
                f"{name} is a kind of keyboard.",
            ],
            0,
            f"{name} is a tool for giving instructions to a computer. Curiosity matters far more than perfect maths.",
        ),
        q(
            f"What is the best first step when learning {name}?",
            [
                "Write tiny programs and experiment.",
                "Memorise every keyword before typing anything.",
                "Wait until you know absolutely everything.",
                "Never make a mistake.",
            ],
            0,
            "Small experiments are how real coders learn. Mistakes are useful clues, not failures.",
        ),
    ]


def _auto_start(lang):
    name = lang["name"]
    correct_ext = lang["file_ext"]
    hello_output = lang.get("hello_output") or lang["hello"]["output"]
    distractors = [ext for ext in OTHER_EXTENSIONS if ext != correct_ext][:3]
    options = [hello_output] + ["Nothing at all", "The file name", "An error message"]
    ext_options = [correct_ext] + distractors
    return [
        q(
            "What does the first program in this lesson print?",
            options,
            0,
            f"Running the program shows: {hello_output}",
        ),
        q(
            f"Which file extension is usually used for {name} code?",
            ext_options,
            0,
            f"{name} files commonly end in {correct_ext}. The extension helps tools recognise the language.",
        ),
    ]


def _question_list(custom, auto):
    items = list(auto)
    if custom:
        items.extend(custom if isinstance(custom, list) else [custom])
    return items


def build_course(lang):
    name = lang["name"]
    label = lang.get("code_label", name)
    v = lang["variables"]
    d = lang["decisions"]
    loop = lang["loops"]
    fn = lang["functions"]
    coll = lang["collections"]
    project = lang["project"]
    coll_title = lang.get("collections_title", "Arrays & lists")
    coll_nav = lang.get("collections_nav", "Collections")

    lessons = []

    # ---------------------------------------------------------------- 1. Intro
    lessons.append(lesson(
        "intro",
        "Welcome",
        f"What is {name}?",
        lang["tagline"],
        f"Meet {name}, find out what makes it special, and see your very first line of code.",
        [
            lead(f"{name} is a programming language. {lang['tagline']} In this course, you'll learn it one small, friendly step at a time."),
            idea(
                "A language is a tool",
                f"A paintbrush is brilliant for painting but useless for hammering a nail. Programming languages are tools too. {name} is especially good for {lang['superpower']}.",
            ),
            h2(f"So, what is {name}?"),
            p(lang["description"]),
            ul(lang["used_for"]),
            fun("Fun fact", lang["fun_fact"]),
            h2(f"A tiny taste of {name}"),
            code(label, lang["hello"]["code"], lang["hello"]["output"], f"hello · {name}"),
            p("That might look like a secret code, but it is really a set of clear instructions. The computer follows them from top to bottom."),
            tip("Read code out loud", "Try reading a line like a sentence. Code is easier to understand when you say what each part does."),
            challenge(
                "Your first mission",
                "Look at the code above and find: (1) the instruction that prints something, and (2) the words inside quotation marks. You don't need to write anything yet.",
            ),
        ],
        _auto_intro(lang),
    ))

    # ---------------------------------------------------------------- 2. Start
    lessons.append(lesson(
        "first-program",
        "First program",
        f"Your first {name} program",
        f"Set up your workspace and make the computer say hello.",
        f"Write, run and understand a complete {name} program — then change it to make it yours.",
        [
            lead("Every coder starts with the same tiny victory: making the computer do something on purpose."),
            idea(
                "A program is a recipe",
                "A recipe lists steps in order. A program does too. Miss a step or put it in the wrong place, and the result can be very different.",
            ),
            h2("Get your workspace ready"),
            p(lang["setup"]),
            steps(lang["setup_steps"]),
            h2("Write the program"),
            code(label, lang["hello"]["code"], None, f"first program · {name}"),
            h2("Run it!"),
            p(lang["run_note"]),
            tip("The output is your proof", "If you see the greeting, your program worked. If not, read the message carefully — it usually points to the line that needs attention."),
            h2("What just happened?"),
            p(lang["start_explain"]),
            lang["start_extra"],
            warn("Tiny details matter", lang["start_warn"]),
            challenge(
                "Make it yours",
                "Change the greeting to include your own name or a joke. Run it again and check that the output changed.",
            ),
        ],
        _auto_start(lang),
        minutes=6,
    ))

    # ---------------------------------------------------------------- 3. Variables
    var_auto = q(
        "What is a variable?",
        [
            "A named box that stores a value.",
            "A kind of computer monitor.",
            "A spelling mistake in code.",
            "A button that turns off the internet.",
        ],
        0,
        "Variables give names to values so your program can remember and reuse them.",
    )
    lessons.append(lesson(
        "variables",
        "Variables",
        "Variables & data types",
        "Give names to numbers, words and true-or-false values.",
        f"Store information in {name} variables and learn the basic data types.",
        [
            lead("Programs need to remember things: a player's score, a pet's name, whether a door is open. Variables are how they do it."),
            idea("Think of labelled boxes", "Imagine a shelf of boxes. Each box has a label (the variable name) and something inside (the value). You can swap what's inside without changing the label."),
            h2("Create some variables"),
            code(label, v["code"], v["output"], "variables in action"),
            p("Each line creates a named storage spot and puts a value inside. Later, the program can use the name instead of repeating the value."),
            h2("Meet the data types"),
            p("Different kinds of information need different types. Here are the everyday ones you'll use first:"),
            table(["Type", "Example", "What it holds"], v["types"]),
            v["note"],
            warn("Names have rules", v["warn"]),
            tip("Choose helpful names", v["tip"]),
            challenge(
                "Build a mini profile",
                "Create variables for your favourite game, your high score, and whether you have beaten the final level. Print all three.",
            ),
        ],
        _question_list(v.get("quiz"), [var_auto]),
    ))

    # ---------------------------------------------------------------- 4. Decisions
    dec_auto = q(
        "What is an if statement used for?",
        [
            "Choosing what to do based on a condition.",
            "Making the screen brighter.",
            "Repeating code forever.",
            "Saving a file to the desktop.",
        ],
        0,
        "An if statement checks a condition. If the condition is true, the matching block of code runs.",
    )
    lessons.append(lesson(
        "decisions",
        "Decisions",
        "Making decisions",
        "Teach your program to choose between different paths.",
        "Use comparisons, if and else so your program can react to different situations.",
        [
            lead("So far, programs have marched straight down the page. Decisions let them look around, choose a path, and react."),
            idea("If this, then that", "Think about getting ready for school: if it is raining, take an umbrella; otherwise, wear sunglasses. Code uses the same everyday logic."),
            h2("Your first decision"),
            code(label, d["code"], d["output"], "choose a path"),
            p(d["explain"]),
            h2("Comparing values"),
            p("Conditions usually compare two values. These symbols are the same idea in many languages:"),
            ul([
                "<code>==</code> — equal to (JavaScript uses <code>===</code> for an exact match)",
                "<code>!=</code> — not equal to",
                "<code>&gt;</code> and <code>&lt;</code> — greater than and less than",
                "<code>&gt;=</code> and <code>&lt;=</code> — greater/less than or equal to",
            ]),
            warn("Watch the equals signs", d["warn"]),
            tip("Plan it out", d["tip"]),
            challenge(
                "Make a helpful robot",
                "Write a decision that prints a different message for a score below 50, a score from 50 to 79, and a score of 80 or more.",
            ),
        ],
        _question_list(d.get("quiz"), [dec_auto]),
    ))

    # ---------------------------------------------------------------- 5. Loops
    loop_auto = q(
        "Why do coders use loops?",
        [
            "To repeat instructions without writing them again and again.",
            "To make the computer run faster than light.",
            "To delete every variable in a program.",
            "To change the colour of the screen.",
        ],
        0,
        "Loops repeat a block of code. They are perfect for things like counting, drawing patterns and working through a list.",
    )
    lessons.append(lesson(
        "loops",
        "Loops",
        "Loops",
        "Make the computer repeat a job without repeating yourself.",
        "Use loops to repeat instructions a set number of times or until something changes.",
        [
            lead("If you had to print the numbers 1 to 100, you could write 100 print lines. A loop does it in three or four."),
            idea("A loop is a repeat button", "Like putting a song on repeat, a loop runs the same instructions again and again — but it usually has a clear stopping point."),
            h2("Loop around"),
            code(label, loop["code"], loop["output"], "a simple loop"),
            p(loop["explain"]),
            h2("Make sure it can stop"),
            p("Every loop needs a way to finish. A counting loop has a starting point, an ending condition, and a step between repeats."),
            warn("Beware the infinite loop", loop["warn"]),
            tip("Start small", loop["tip"]),
            challenge(
                "Print a countdown",
                "Use a loop to count down from 5 to 1, then print 'Blast off!'. Change the starting number to launch from 10.",
            ),
        ],
        _question_list(loop.get("quiz"), [loop_auto]),
    ))

    # ---------------------------------------------------------------- 6. Functions
    fn_auto = q(
        "What does a function's return statement do?",
        [
            "Sends a value back to the code that called the function.",
            "Turns off the computer.",
            "Creates a new folder.",
            "Changes the font size.",
        ],
        0,
        "A function can do a job and send a result back. That result is called its return value.",
    )
    lessons.append(lesson(
        "functions",
        "Functions",
        "Functions",
        "Wrap a useful job into a reusable mini-recipe.",
        "Create named blocks of code, pass in information, and get a result back.",
        [
            lead("Good coders avoid repeating themselves. A function lets you write a job once, give it a name, and use it whenever you need it."),
            idea("A function is a mini recipe", "The recipe has a name, ingredients (inputs), and a finished dish (the result). Call its name, hand it the ingredients, and it does the work."),
            h2("Write and call a function"),
            code(label, fn["code"], fn["output"], "reuse this recipe"),
            p(fn["explain"]),
            h2("Why functions are awesome"),
            ul([
                "Write a job once and reuse it many times.",
                "Give complicated code a clear, friendly name.",
                "Fix a bug in one place instead of ten.",
                "Split a big problem into smaller pieces.",
            ]),
            warn("Inputs and outputs matter", fn["warn"]),
            tip("Name the job, not the steps", fn["tip"]),
            challenge(
                "Make a helper",
                "Write a function that takes a player's name and score, then returns a message such as 'Maya scored 95 points!'.",
            ),
        ],
        _question_list(fn.get("quiz"), [fn_auto]),
    ))

    # ---------------------------------------------------------------- 7. Collections
    coll_auto = q(
        "What is the index of the first item in most collections?",
        ["0", "1", "10", "-1"],
        0,
        "Most text-based languages start counting collection positions at 0. The first item is at index 0, the second at index 1.",
    )
    lessons.append(lesson(
        "collections",
        coll_nav,
        coll_title,
        "Keep many related values together.",
        "Store and work with groups of values instead of one giant pile of separate variables.",
        [
            lead("One score variable is fine. Fifty separate score variables is chaos. Collections keep related values together."),
            idea("Think of numbered lockers", "A collection is like a row of lockers. Each locker has a number (its index) and holds one item. You can open one locker or walk through all of them."),
            h2("Store a group of values"),
            code(label, coll["code"], coll["output"], "working with a collection"),
            p(coll["explain"]),
            warn("Indexes have limits", coll["warn"]),
            tip("Loop through it", coll["tip"]),
            challenge(
                "Plan a playlist",
                "Make a collection containing three songs. Print the first song, add one more song, then print the whole collection.",
            ),
        ],
        _question_list(coll.get("quiz"), [coll_auto]),
    ))

    # ---------------------------------------------------------------- 8. Project
    lessons.append(lesson(
        "project",
        "Project",
        project["title"],
        project["summary"],
        project["goal"],
        [
            lead(project["brief"]),
            idea("Build first, polish later", "A small finished project teaches more than a huge unfinished one. Build the basic version, run it, then add one improvement."),
            h2("Your mission"),
            checklist(project["steps"]),
            h2("Starter code"),
            code(label, project["code"], project.get("output"), project.get("code_title", "mini project")),
            p(project["explain"]),
            h2("Level up"),
            p("Finished the basics? Pick one idea from this list and make the project yours:"),
            ul(project["extras"]),
            warn("Change one thing at a time", "If something breaks after an edit, undo your last change and read the error. Small experiments are easier to debug than ten at once."),
            challenge(
                "Show and tell",
                "Run your project for a friend or family member. Explain one line they would find surprising.",
            ),
            fun("You did it!", f"You've now met the foundations of {name}: programs, variables, decisions, loops, functions and collections. That is a real coding toolkit."),
        ],
        [
            q(
                "Which combination best describes the skills you used in this project?",
                [
                    "Variables, decisions, loops, functions and collections.",
                    "Only changing the font.",
                    "Only writing comments.",
                    "Copying other people's code with no changes.",
                ],
                0,
                "Real projects combine several small ideas. This project intentionally brings the whole course together.",
            ),
            q(
                "Your project shows an error. What is the best next move?",
                [
                    "Read the error message, find the first small problem, and fix it.",
                    "Delete the whole project and start over immediately.",
                    "Ignore the error and hope it disappears.",
                    "Add lots of new features at once.",
                ],
                0,
                "Errors are clues. Fixing one small thing at a time is the calm, effective way to debug.",
            ),
        ],
        minutes=8,
    ))

    return lessons
