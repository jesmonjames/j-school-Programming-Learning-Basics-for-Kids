"""C++ course content."""

from .kit import p, q

LANGUAGE = {
    "slug": "cpp",
    "name": "C++",
    "monogram": "C++",
    "code_label": "C++",
    "category": "builders",
    "accent": "#0068a8",
    "soft": "#e4f4ff",
    "tagline": "Build games, robots and fast software.",
    "summary": "C++ is C with extra superpowers: objects, collections and tools for huge, fast projects.",
    "description": "C++ arrived in 1985 as a way to add bigger ideas to C without losing its speed. Today it powers game engines such as Unreal, browsers, robots, trading systems and the software behind 3D graphics. It is a serious language that rewards careful practice.",
    "age": "12+",
    "setup_label": "A C++ compiler (g++ or online)",
    "superpower": "high-performance games, engines, robotics and large software",
    "used_for": [
        "Making 3D games with Unreal Engine.",
        "Building fast desktop apps and tools.",
        "Programming robots and simulation software.",
        "Creating graphics engines and embedded systems.",
    ],
    "why": [
        "It teaches both low-level control and big-picture design.",
        "It is used in competitive programming and real game studios.",
        "Learning it makes other C-family languages easier.",
    ],
    "fun_fact": "C++ creator Bjarne Stroustrup once said C++ is designed so you don't have to use every feature. You can begin with a small, friendly subset and add more power as you grow.",
    "hello": {
        "code": """#include <iostream>
using namespace std;

int main() {
    cout << "Hello, world!" << endl;
    return 0;
}""",
        "output": "Hello, world!",
    },
    "setup": "Install a compiler such as g++ with MinGW on Windows, or use an online C++ compiler. Save your file as hello.cpp, compile, then run it.",
    "setup_steps": [
        "Create a file called hello.cpp.",
        "Paste in the program exactly as shown.",
        "Compile with `g++ hello.cpp -o hello`.",
        "Run it with `./hello` (or `hello.exe` on Windows).",
    ],
    "run_note": "Compiling turns C++ into a program the computer can run. If the compiler complains, start with its first error line. Later errors are often caused by the first one.",
    "start_explain": "<code>#include &lt;iostream&gt;</code> brings in input/output stream tools. <code>cout</code> means console out, and <code>&lt;&lt;</code> sends text toward it. <code>endl</code> ends the line.",
    "start_extra": p("<code>using namespace std;</code> is a shortcut so we can write <code>cout</code> instead of <code>std::cout</code>. In bigger projects, many coders prefer to type the <code>std::</code> prefix so it is always clear where a tool comes from."),
    "start_warn": "C++ is strict about semicolons and curly braces. Every statement usually ends with a semicolon, and every opening brace needs a closing one.",
    "file_ext": ".cpp",
    "variables": {
        "code": """#include <iostream>
#include <string>
using namespace std;

int main() {
    string name = "Maya";
    int age = 11;
    double height = 1.42;
    bool likesCoding = true;

    cout << "Hi, " << name << endl;
    cout << "Age: " << age << endl;
    cout << "Height: " << height << endl;
    cout << boolalpha << "Likes coding? " << likesCoding << endl;
    return 0;
}""",
        "output": """Hi, Maya
Age: 11
Height: 1.42
Likes coding? true""",
        "types": [
            ("string", '"Maya"', "Text made from characters."),
            ("int", "11", "A whole number."),
            ("double", "1.42", "A decimal number with good precision."),
            ("bool", "true / false", "A true-or-false value."),
        ],
        "note": p("<code>boolalpha</code> tells <code>cout</code> to display booleans as <code>true</code> or <code>false</code> instead of the default 1 and 0. It stays switched on for later output."),
        "warn": "Unlike Python or JavaScript, C++ needs you to write the type before the variable name. That type cannot change later.",
        "tip": "Use descriptive names and avoid single letters except for tiny loop counters. Future-you will thank present-you.",
        "quiz": q(
            "Which type should you use for a decimal such as 1.42?",
            ["double", "int", "bool", "string"],
            0,
            "<code>double</code> stores numbers with a decimal point and plenty of precision. <code>int</code> stores whole numbers only.",
        ),
    },
    "decisions": {
        "code": """#include <iostream>
using namespace std;

int main() {
    int score = 85;

    if (score >= 90) {
        cout << "Gold star!" << endl;
    } else if (score >= 80) {
        cout << "Great job!" << endl;
    } else {
        cout << "Keep practising!" << endl;
    }
    return 0;
}""",
        "output": "Great job!",
        "explain": "C++ checks the conditions in order. Since 85 is at least 80, it prints Great job! and skips the remaining branches.",
        "warn": "Do not mix up <code>=</code> (put a value in) with <code>==</code> (compare two values). In C++, a condition using <code>=</code> is a bug waiting to happen.",
        "tip": "For many fixed choices, a <code>switch</code> statement can be tidier than a long if/else chain. Use <code>if</code> for ranges and comparisons.",
        "quiz": q(
            "Which comparison means \"less than or equal to\"?",
            ["<=", "=<", "=>", "><"],
            0,
            "<code>&lt;=</code> checks less than or equal. The arrow always points from the smaller side to the larger side.",
        ),
    },
    "loops": {
        "code": """#include <iostream>
using namespace std;

int main() {
    for (int lap = 1; lap <= 3; lap++) {
        cout << "Lap " << lap << endl;
    }
    return 0;
}""",
        "output": """Lap 1
Lap 2
Lap 3""",
        "explain": "The <code>for</code> loop declares <code>lap</code>, checks that it is 3 or less, prints, then increments. After the third pass, <code>lap</code> becomes 4 and the loop ends.",
        "warn": "If you forget <code>lap++</code>, the condition never changes and your loop can run forever. Always ask: what moves this loop toward stopping?",
        "tip": "C++11 added range-based loops: <code>for (int score : scores)</code> visits each item without index maths.",
        "quiz": q(
            "How many times does a loop from 1 to 5 with <= run?",
            ["5", "4", "6", "1"],
            0,
            "It runs for 1, 2, 3, 4 and 5 — five passes. The <= includes the endpoint.",
        ),
    },
    "functions": {
        "code": """#include <iostream>
using namespace std;

int add(int a, int b) {
    return a + b;
}

int main() {
    cout << add(4, 7) << endl;
    return 0;
}""",
        "output": "11",
        "explain": "<code>add</code> takes two integers and returns an integer. C++ automatically checks that the value returned matches the declared type. The caller can use the result immediately or store it.",
        "warn": "A function with return type <code>int</code> should return an integer on every possible path. If it might not, use <code>void</code> if it returns nothing.",
        "tip": "Keep function names about their job and parameters meaningful: <code>calculateAverage(int total, int count)</code> is much clearer than <code>doStuff(int a, int b)</code>.",
        "quiz": q(
            "What part of a function tells C++ what kind of value comes back?",
            ["The return type before the name", "The semicolon", "The curly braces", "The endl"],
            0,
            "The type before the function name — such as <code>int add(...)</code> — is the return type.",
        ),
    },
    "collections": {
        "collections_title": "Vectors & arrays",
        "collections_nav": "Vectors",
        "code": """#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<int> scores = {90, 85, 100};
    scores.push_back(88);

    int total = 0;
    for (int score : scores) {
        total += score;
    }

    cout << "Total: " << total << endl;
    cout << "Count: " << scores.size() << endl;
    return 0;
}""",
        "output": """Total: 363
Count: 4""",
        "explain": "A <code>vector</code> is a flexible array that can grow. <code>push_back</code> adds an item. The range-based loop visits every score without needing an index.",
        "warn": "Reading <code>scores[10]</code> when the vector is shorter does not always produce a friendly error. Use <code>scores.size()</code> and loops to stay in range.",
        "tip": "Prefer <code>vector</code> to a raw array while learning. It remembers its own size and grows automatically.",
        "quiz": q(
            "Which method adds an item to the end of a vector?",
            ["push_back()", "append_end()", "add()", "insert_last()"],
            0,
            "<code>push_back()</code> adds a new item to the end of a <code>std::vector</code>.",
        ),
    },
    "project": {
        "title": "Project: Arcade Leaderboard",
        "summary": "Build a leaderboard that sorts scores and finds the top player.",
        "goal": "Combine vectors, loops, sorting and functions in a small game-style project.",
        "brief": "Your arcade machine needs a leaderboard. Store a handful of scores, sort them from highest to lowest, and show the top three.",
        "steps": [
            "Create a vector of integer scores.",
            "Add a new score with push_back.",
            "Sort the vector from highest to lowest.",
            "Loop over the top three entries and print a medal label.",
        ],
        "code": """#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    vector<int> scores = {90, 85, 100, 88};
    scores.push_back(95);

    sort(scores.begin(), scores.end(), greater<int>());

    cout << "LEADERBOARD" << endl;
    for (int i = 0; i < 3; i++) {
        cout << i + 1 << ". " << scores[i] << " points" << endl;
    }
    return 0;
}""",
        "output": """LEADERBOARD
1. 100 points
2. 95 points
3. 90 points""",
        "explain": "<code>sort</code> rearranges the vector. <code>greater&lt;int&gt;()</code> tells it to put bigger numbers first. The loop prints only the first three entries.",
        "extras": [
            "Print all the scores instead of just the top three.",
            "Add a player-name vector and print names beside scores.",
            "Ask the user for a new score with <code>cin</code> and add it.",
        ],
        "code_title": "arcade leaderboard",
    },
}
