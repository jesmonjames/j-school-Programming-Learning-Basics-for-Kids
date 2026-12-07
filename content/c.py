"""C course content."""

from .kit import p, q, table

LANGUAGE = {
    "slug": "c",
    "name": "C",
    "monogram": "C",
    "code_label": "C",
    "category": "power",
    "accent": "#4a5fbf",
    "soft": "#e9ecff",
    "tagline": "The tiny language with giant power.",
    "summary": "C is fast, compact and close to the machine. It powers operating systems, games and gadgets.",
    "description": "C was created in the early 1970s and is still everywhere: inside Windows, Linux, game engines, microcontrollers and even the tools that run other languages. It asks you to manage details carefully, which makes it a brilliant place to learn how computers really work.",
    "age": "11+",
    "setup_label": "A C compiler (GCC, Clang or online)",
    "superpower": "speed, operating systems, electronics and understanding how computers work",
    "used_for": [
        "Building operating systems and device drivers.",
        "Programming robots, sensors and microcontrollers.",
        "Making fast game engines and graphics tools.",
        "Learning what happens under the hood of other languages.",
    ],
    "why": [
        "It is small enough to learn the core rules deeply.",
        "Many later languages borrow its syntax.",
        "It gives you real control over memory and speed.",
    ],
    "fun_fact": "The Unix operating system was rewritten in C in 1973. That bold move helped C spread around the world — and Unix-like systems still run much of the internet today.",
    "hello": {
        "code": """#include <stdio.h>

int main(void) {
    printf("Hello, world!\\n");
    return 0;
}""",
        "output": "Hello, world!",
    },
    "setup": "Install a C compiler such as GCC (MinGW on Windows) or use an online C compiler. You write code in a file ending in .c, compile it, then run the generated program.",
    "setup_steps": [
        "Create a file called hello.c in your editor.",
        "Type the program exactly as shown.",
        "Compile it with `gcc hello.c -o hello`.",
        "Run it with `./hello` (or `hello.exe` on Windows).",
    ],
    "run_note": "Compiling turns your human-readable C file into a machine-readable program. If the compiler shows errors, read the first one carefully: it usually names the line that confused it.",
    "start_explain": "<code>#include &lt;stdio.h&gt;</code> brings in the standard input/output tools, including <code>printf</code>. Every C program needs <code>main()</code>, the starting point. <code>printf</code> prints text, and <code>\\n</code> moves to a new line.",
    "start_extra": p("The <code>return 0;</code> at the end tells the operating system that the program finished successfully. C statements end with a semicolon, like the full stop at the end of a sentence."),
    "start_warn": "C is picky about semicolons, capital letters and matching braces. A single missing semicolon can produce a pile of confusing errors.",
    "file_ext": ".c",
    "variables": {
        "code": """#include <stdio.h>

int main(void) {
    int age = 11;
    float height = 1.42f;
    char grade = 'A';
    char name[] = "Maya";

    printf("Hi, %s\\n", name);
    printf("Age: %d\\n", age);
    printf("Height: %.2f\\n", height);
    printf("Grade: %c\\n", grade);
    return 0;
}""",
        "output": """Hi, Maya
Age: 11
Height: 1.42
Grade: A""",
        "types": [
            ("int", "11", "A whole number."),
            ("float", "1.42f", "A decimal number."),
            ("char", "'A'", "One character in single quotes."),
            ("char[]", '"Maya"', "A string made from an array of characters."),
        ],
        "note": p("C needs you to state each variable's type up front. The <code>%d</code>, <code>%f</code>, <code>%c</code> and <code>%s</code> codes tell <code>printf</code> how to display each type."),
        "warn": "Use the matching format code for each value. Passing an <code>int</code> to <code>%f</code> can print nonsense, because C trusts you to get the types right.",
        "tip": "Variable names can use letters, digits and underscores, but cannot start with a digit. Choose names like <code>score</code> or <code>player_health</code>.",
        "quiz": q(
            "Which format code prints a whole number?",
            ["%d", "%s", "%c", "%f"],
            0,
            "<code>%d</code> prints an integer. <code>%s</code> is for strings, <code>%c</code> for characters and <code>%f</code> for decimals.",
        ),
    },
    "decisions": {
        "code": """#include <stdio.h>

int main(void) {
    int score = 85;

    if (score >= 90) {
        printf("Gold star!\\n");
    } else if (score >= 80) {
        printf("Great job!\\n");
    } else {
        printf("Keep practising!\\n");
    }
    return 0;
}""",
        "output": "Great job!",
        "explain": "C checks each condition in order. The score is not 90 or more, but it is 80 or more, so the second branch runs.",
        "warn": "Remember that <code>=</code> assigns a value and <code>==</code> compares. Writing <code>if (score = 90)</code> is valid C, but it changes the score instead of checking it.",
        "tip": "Use braces <code>{ }</code> around each branch, even when there is only one line. It keeps the structure clear and prevents accidental bugs.",
        "quiz": q(
            "Which condition checks whether score is at least 80?",
            ["score >= 80", "score = 80", "score <= 80", "score == 80"],
            0,
            "<code>&gt;=</code> means greater than or equal to. A score of 85 would pass this check.",
        ),
    },
    "loops": {
        "code": """#include <stdio.h>

int main(void) {
    for (int lap = 1; lap <= 3; lap++) {
        printf("Lap %d\\n", lap);
    }
    return 0;
}""",
        "output": """Lap 1
Lap 2
Lap 3""",
        "explain": "The <code>for</code> loop has three parts: start at 1, continue while <code>lap &lt;= 3</code>, and add one after each pass with <code>lap++</code>. Each pass prints one line.",
        "warn": "If the loop condition never becomes false, the program will run forever. Use Ctrl+C in the terminal to stop a runaway program.",
        "tip": "Declare the counting variable right inside the <code>for</code> loop when it is only needed there. That keeps its scope small and tidy.",
        "quiz": q(
            "What does <code>lap++</code> do?",
            ["Adds 1 to lap", "Prints lap", "Multiplies lap by 2", "Stops the loop"],
            0,
            "The <code>++</code> operator increases the value by one. That is how this loop moves toward its stopping point.",
        ),
    },
    "functions": {
        "code": """#include <stdio.h>

int add(int a, int b) {
    return a + b;
}

int main(void) {
    int result = add(4, 7);
    printf("4 + 7 = %d\\n", result);
    return 0;
}""",
        "output": "4 + 7 = 11",
        "explain": "The function <code>add</code> takes two integers and returns their sum. <code>main</code> calls it, stores the result, and prints it. The return type <code>int</code> promises that the function gives back a whole number.",
        "warn": "C reads from top to bottom. If a function is defined below <code>main</code>, add a prototype above <code>main</code> so the compiler knows it is coming.",
        "tip": "Keep functions focused on one job. A function called <code>add</code> should add things — not also print a menu and save a file.",
        "quiz": q(
            "What value does <code>add(4, 7)</code> return?",
            ["11", "47", "3", "4"],
            0,
            "The parameters <code>a</code> and <code>b</code> receive 4 and 7. The function returns their sum: 11.",
        ),
    },
    "collections": {
        "collections_title": "Arrays",
        "collections_nav": "Arrays",
        "code": """#include <stdio.h>

int main(void) {
    int scores[3] = {90, 85, 100};
    int total = 0;

    for (int i = 0; i < 3; i++) {
        total += scores[i];
    }

    printf("Total: %d\\n", total);
    return 0;
}""",
        "output": "Total: 275",
        "explain": "An array stores values of the same type in a numbered row. The first item is <code>scores[0]</code>. The loop visits 0, 1 and 2 to add each score to the total.",
        "warn": "C arrays have a fixed size and do not check whether an index exists. Accessing <code>scores[99]</code> is a serious bug, not a friendly error message.",
        "tip": "Use a constant for the array size, such as <code>#define SIZE 3</code>, then use <code>SIZE</code> in the loop. Changing the size later becomes much safer.",
        "quiz": q(
            "What is the index of the last item in an array of 3 items?",
            ["2", "3", "1", "0"],
            0,
            "C arrays start at index 0, so three items use indexes 0, 1 and 2. The last index is size minus one.",
        ),
    },
    "project": {
        "title": "Project: High Score Board",
        "summary": "Build a C program that finds the best score and average.",
        "goal": "Combine arrays, loops, conditions and formatted output.",
        "brief": "You are making the score display for a tiny arcade cabinet. Store four scores, find the highest, and calculate the average.",
        "steps": [
            "Create an int array with four scores.",
            "Loop through the scores to add them up.",
            "Use an if statement to track the best score.",
            "Print the best score and the average with two decimal places.",
        ],
        "code": """#include <stdio.h>

int main(void) {
    int scores[4] = {9, 8, 10, 10};
    int best = scores[0];
    int total = 0;

    for (int i = 0; i < 4; i++) {
        total += scores[i];
        if (scores[i] > best) {
            best = scores[i];
        }
    }

    printf("Best: %d\\n", best);
    printf("Average: %.2f\\n", (float)total / 4);
    return 0;
}""",
        "output": """Best: 10
Average: 9.25""",
        "explain": "The loop does two jobs per score: add it to the total and compare it with the current best. The cast <code>(float)</code> makes the division produce a decimal instead of throwing away the remainder.",
        "extras": [
            "Add a sixth score and update the array and loop.",
            "Print a message when the average is 9 or higher.",
            "Use a second loop to print each score on its own line.",
        ],
        "code_title": "high score board",
    },
}
