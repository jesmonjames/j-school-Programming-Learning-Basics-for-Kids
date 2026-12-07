"""C# course content."""

from .kit import p, q

LANGUAGE = {
    "slug": "csharp",
    "name": "C#",
    "monogram": "C#",
    "code_label": "C#",
    "category": "builders",
    "accent": "#7d2b8c",
    "soft": "#f4e6f8",
    "tagline": "Make games and apps with Microsoft's friendly powerhouse.",
    "summary": "C# is a modern language used for Unity games, Windows apps, websites and much more.",
    "description": "C# (say \"C sharp\") was created by Microsoft in 2000. It combines the speed and structure of C-family languages with helpful features that catch mistakes early. It is the main language of the Unity game engine, so it is a favourite of indie game makers.",
    "age": "11+",
    "setup_label": ".NET SDK or an online C# editor",
    "superpower": "Unity games, desktop apps and dependable business software",
    "used_for": [
        "Making 2D and 3D games in Unity.",
        "Building Windows apps and tools.",
        "Creating websites and web APIs with .NET.",
        "Writing software for robots, cloud services and more.",
    ],
    "why": [
        "A clean, readable syntax with helpful compiler messages.",
        "Unity makes game development genuinely accessible.",
        "Powerful tools for building complete apps.",
    ],
    "fun_fact": "C# was designed by Anders Hejlsberg's team and named with the musical \"sharp\" symbol — a small nod to C++ and the idea of a language that keeps evolving.",
    "hello": {
        "code": """Console.WriteLine("Hello, world!");""",
        "output": "Hello, world!",
    },
    "setup": "Install the .NET SDK, or use an online C# editor. Create a console project with `dotnet new console`, then open the Program.cs file it creates.",
    "setup_steps": [
        "Install the .NET SDK (or open an online C# editor).",
        "Run `dotnet new console -o HelloCSharp` to create a project.",
        "Open Program.cs and replace the sample line with the greeting.",
        "Run `dotnet run` from inside the project folder.",
    ],
    "run_note": "`dotnet run` builds and runs your project. Modern C# supports top-level statements, which let a small program start without writing a full class and Main method.",
    "start_explain": "<code>Console.WriteLine()</code> writes a line to the terminal. C# uses namespaces and classes in bigger projects, but top-level statements let you focus on the greeting right now.",
    "start_extra": p("Comments start with <code>//</code>. You can also use <code>/* ... */</code> for a note that stretches over several lines. The compiler ignores both."),
    "start_warn": "C# is case-sensitive and uses semicolons. <code>Console</code> starts with a capital letter, and <code>writeLine</code> is not the same as <code>WriteLine</code>.",
    "file_ext": ".cs",
    "variables": {
        "code": """string name = "Maya";
int age = 11;
double height = 1.42;
bool likesCoding = true;

Console.WriteLine($"Hi, {name}");
Console.WriteLine($"Age: {age}");
Console.WriteLine($"Height: {height}");
Console.WriteLine($"Likes coding? {likesCoding}");""",
        "output": """Hi, Maya
Age: 11
Height: 1.42
Likes coding? True""",
        "types": [
            ("string", '"Maya"', "Text inside double quotes."),
            ("int", "11", "A whole number."),
            ("double", "1.42", "A decimal number."),
            ("bool", "true / false", "A true-or-false value."),
        ],
        "note": p("The <code>$</code> before a string turns it into an interpolated string. Anything inside <code>{ }</code> is evaluated and placed into the text."),
        "warn": "C# is statically typed: once a variable is an <code>int</code>, it stores integers, not text. This catches mistakes early but means choosing types carefully.",
        "tip": "Use <code>var</code> when the type is obvious from the right side, such as <code>var name = \"Maya\";</code>. Some teams prefer explicit types; both are common.",
        "quiz": q(
            "Which line correctly stores text in C#?",
            ['string name = "Maya";', "name = string('Maya');", 'text name = "Maya";', "string name = 'Maya';"],
            0,
            "C# uses the <code>string</code> type and double quotes for text values.",
        ),
    },
    "decisions": {
        "code": """int score = 85;

if (score >= 90)
{
    Console.WriteLine("Gold star!");
}
else if (score >= 80)
{
    Console.WriteLine("Great job!");
}
else
{
    Console.WriteLine("Keep practising!");
}""",
        "output": "Great job!",
        "explain": "C# evaluates the if/else chain in order. The score of 85 satisfies the second condition, so that block runs.",
        "warn": "Use <code>==</code> for comparison and <code>=</code> for assignment. C# will usually catch the mistake, but clear code is better than relying on the compiler.",
        "tip": "For a list of fixed choices, try a <code>switch</code> statement or expression. It can be easier to read than many else-if branches.",
        "quiz": q(
            "Which boolean operator means both conditions must be true?",
            ["&&", "||", "!", "=="],
            0,
            "The <code>&amp;&amp;</code> operator means AND. Both sides must be true for the whole expression to be true.",
        ),
    },
    "loops": {
        "code": """for (int lap = 1; lap <= 3; lap++)
{
    Console.WriteLine($"Lap {lap}");
}""",
        "output": """Lap 1
Lap 2
Lap 3""",
        "explain": "The loop starts at 1, runs while <code>lap &lt;= 3</code>, and increments after each pass. The interpolated string prints the current lap number.",
        "warn": "If the loop variable never changes, the condition stays true forever. Always identify the exact step that brings the loop closer to its end.",
        "tip": "<code>foreach</code> is perfect for visiting every item in a collection: <code>foreach (int score in scores)</code>.",
        "quiz": q(
            "Which loop is best for visiting every item in an array when the index does not matter?",
            ["foreach", "while", "do-while", "switch"],
            0,
            "<code>foreach</code> gives you each item directly, with no index bookkeeping.",
        ),
    },
    "functions": {
        "code": """int Add(int a, int b)
{
    return a + b;
}

Console.WriteLine(Add(4, 7));""",
        "output": "11",
        "explain": "This is a local function. It declares two integer parameters, returns their sum, and is called from the top-level code. C# checks that the returned value matches the <code>int</code> return type.",
        "warn": "A method must return a value on every path when its return type is not <code>void</code>. If it can finish without returning, the compiler will complain.",
        "tip": "Small methods with clear names are easier to test. If a method needs the word \"and\" to describe it, consider splitting it.",
        "quiz": q(
            "What does <code>return</code> do in a C# method?",
            ["Sends a value back to the caller and ends the method", "Prints a value", "Starts the method again", "Deletes a variable"],
            0,
            "<code>return</code> hands a result back to the code that called the method, then leaves the method immediately.",
        ),
    },
    "collections": {
        "collections_title": "Arrays & lists",
        "collections_nav": "Collections",
        "code": """int[] scores = { 90, 85, 100 };
var pets = new List<string> { "Rocket", "Mochi" };
pets.Add("Ziggy");

int total = 0;
foreach (int score in scores)
{
    total += score;
}

Console.WriteLine($"Total: {total}");
Console.WriteLine($"Pets: {pets.Count}");""",
        "output": """Total: 275
Pets: 3""",
        "explain": "An array has a fixed size. A <code>List</code> can grow with <code>Add</code>. <code>foreach</code> visits each item, and <code>Count</code> tells you how many pets are in the list.",
        "warn": "Arrays start at index 0. Reading an index outside the array throws an <code>IndexOutOfRangeException</code>. Use the collection's length or count to stay safe.",
        "tip": "A <code>List&lt;int&gt;</code> is usually more flexible than <code>int[]</code> when the number of items may change.",
        "quiz": q(
            "Which C# collection can grow after it is created?",
            ["List<string>", "string[]", "int[]", "bool[]"],
            0,
            "Arrays have a fixed size. <code>List&lt;T&gt;</code> supports adding and removing items.",
        ),
    },
    "project": {
        "title": "Project: Score Stats",
        "summary": "Build a C# stats program that finds the best score and average.",
        "goal": "Practice arrays, foreach loops, conditions and formatted output.",
        "brief": "A school coding club wants a quick summary of its game scores. Build a console app that reads four scores and reports the best and average.",
        "steps": [
            "Store four scores in an int array.",
            "Use foreach to add up the scores and find the best one.",
            "Calculate the average as a double.",
            "Print the results with one decimal place.",
        ],
        "code": """int[] scores = { 9, 8, 10, 10 };
int total = 0;
int best = scores[0];

foreach (int score in scores)
{
    total += score;
    if (score > best)
    {
        best = score;
    }
}

double average = (double)total / scores.Length;
Console.WriteLine($"Best: {best}");
Console.WriteLine($"Average: {average:F1}");

if (average >= 9)
{
    Console.WriteLine("Superstar status!");
}""",
        "output": """Best: 10
Average: 9.3
Superstar status!""",
        "explain": "The cast <code>(double)</code> makes the division keep decimal places. The <code>:F1</code> format shows one digit after the decimal. The loop does double duty: total and best.",
        "extras": [
            "Add two more scores and check that the average updates.",
            "Print each score with a star rating.",
            "Let a user type in scores with <code>Console.ReadLine()</code>.",
        ],
        "code_title": "score stats",
    },
}
