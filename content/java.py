"""Java course content."""

from .kit import p, q

LANGUAGE = {
    "slug": "java",
    "name": "Java",
    "monogram": "J",
    "code_label": "Java",
    "category": "builders",
    "accent": "#c45b00",
    "soft": "#fff0dc",
    "tagline": "Write once, run almost anywhere.",
    "summary": "Java powers Android apps, Minecraft servers, banking systems and enormous enterprise software.",
    "description": "Java was released in 1995 with a bold promise: write your program once and run it on many kinds of computers. It runs on a virtual machine, which makes it portable. It is strongly typed, widely taught and still one of the most popular languages in the world.",
    "age": "11+",
    "setup_label": "JDK (or an online Java editor)",
    "superpower": "Android apps, servers, big systems and dependable software",
    "used_for": [
        "Building Android apps.",
        "Running Minecraft servers and mods.",
        "Creating large web services and banking systems.",
        "Learning object-oriented programming properly.",
    ],
    "why": [
        "A clear, structured language with lots of learning material.",
        "It runs on many devices without major rewrites.",
        "A strong foundation for Android and backend development.",
    ],
    "fun_fact": "Minecraft's original version was built in Java. The game became so popular that 'Minecraft Java Edition' still carries the language's name.",
    "hello": {
        "code": """public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, world!");
    }
}""",
        "output": "Hello, world!",
    },
    "setup": "Install a Java Development Kit (JDK), or use an online Java editor. Save your file with the same name as the public class — Hello.java for the first example.",
    "setup_steps": [
        "Install a JDK (version 17 or newer is a good choice).",
        "Create a file called Hello.java.",
        "Type the program exactly as shown.",
        "Compile with `javac Hello.java`, then run with `java Hello`.",
    ],
    "run_note": "Java compiles to bytecode that runs on the Java Virtual Machine. If you rename the public class, rename the file to match it or the compiler will complain.",
    "start_explain": "Every Java program lives inside a class. The <code>main</code> method is the starting point. <code>System.out.println</code> prints a line to the terminal, and <code>String[] args</code> is a place for command-line information.",
    "start_extra": p("Java rewards clear structure. Curly braces define blocks, and every statement ends with a semicolon. Indentation does not affect the program, but it makes the structure much easier for humans to read."),
    "start_warn": "Java is case-sensitive. <code>System</code>, <code>String</code> and the exact spelling of <code>println</code> all matter. A file named Hello.java cannot contain <code>public class HelloWorld</code>.",
    "file_ext": ".java",
    "variables": {
        "code": """public class Main {
    public static void main(String[] args) {
        String name = "Maya";
        int age = 11;
        double height = 1.42;
        boolean likesCoding = true;

        System.out.println("Hi, " + name);
        System.out.println("Age: " + age);
        System.out.println("Height: " + height);
        System.out.println("Likes coding? " + likesCoding);
    }
}""",
        "output": """Hi, Maya
Age: 11
Height: 1.42
Likes coding? true""",
        "types": [
            ("String", '"Maya"', "Text, with a capital S."),
            ("int", "11", "A whole number."),
            ("double", "1.42", "A decimal number."),
            ("boolean", "true / false", "A true-or-false value."),
        ],
        "note": p("<code>String</code> is a class, which is why it starts with a capital letter. The other basic types are lowercase. <code>final</code> creates a value that cannot be reassigned, similar to a constant."),
        "warn": "Java needs an explicit type for each variable, and that type is fixed. You cannot put a word into a variable declared as <code>int</code>.",
        "tip": "Use <code>String.format</code> or <code>System.out.printf</code> when you need neatly formatted output with decimal places.",
        "quiz": q(
            "Which declaration creates a decimal number?",
            ["double height = 1.42;", "int height = 1.42;", "String height = 1.42;", "boolean height = 1.42;"],
            0,
            "<code>double</code> is Java's common type for decimal values. <code>int</code> would reject 1.42.",
        ),
    },
    "decisions": {
        "code": """public class Main {
    public static void main(String[] args) {
        int score = 85;

        if (score >= 90) {
            System.out.println("Gold star!");
        } else if (score >= 80) {
            System.out.println("Great job!");
        } else {
            System.out.println("Keep practising!");
        }
    }
}""",
        "output": "Great job!",
        "explain": "Java checks the conditions from top to bottom. The score is 85, so the second condition is the first one that matches.",
        "warn": "In Java, an <code>if</code> condition must be a boolean. Unlike C, you cannot use a number as a stand-in for true or false.",
        "tip": "For fixed values like days of the week, a <code>switch</code> statement can make the choices much easier to read.",
        "quiz": q(
            "Which operator checks whether two values are equal in Java?",
            ["==", "=", "===", "!="],
            0,
            "Java uses <code>==</code> for equality. The single <code>=</code> assigns a value, and <code>===</code> is not Java syntax.",
        ),
    },
    "loops": {
        "code": """public class Main {
    public static void main(String[] args) {
        for (int lap = 1; lap <= 3; lap++) {
            System.out.println("Lap " + lap);
        }
    }
}""",
        "output": """Lap 1
Lap 2
Lap 3""",
        "explain": "The loop declares an integer, checks the condition before each pass, and increments after each pass. When <code>lap</code> becomes 4, the loop stops.",
        "warn": "A loop with a condition that never changes will run forever. Make sure the loop body or update step moves the condition toward false.",
        "tip": "The enhanced for loop, <code>for (int score : scores)</code>, is great for visiting every item in an array or list.",
        "quiz": q(
            "Which loop is best when you know exactly how many times to repeat?",
            ["for loop", "if statement", "switch statement", "try block"],
            0,
            "A counting <code>for</code> loop is designed for a known number of repetitions.",
        ),
    },
    "functions": {
        "code": """public class Main {
    static int add(int a, int b) {
        return a + b;
    }

    public static void main(String[] args) {
        int result = add(4, 7);
        System.out.println("4 + 7 = " + result);
    }
}""",
        "output": "4 + 7 = 11",
        "explain": "The <code>static</code> method belongs to the class itself, so <code>main</code> can call it directly. It accepts two integers and returns their sum. The return type must match the value you return.",
        "warn": "A method declared to return <code>int</code> must return an integer on every path. For methods that only print, use <code>void</code> instead.",
        "tip": "Java calls functions methods when they live inside a class. For now, think of a static method as a named recipe that does not need an object.",
        "quiz": q(
            "What is the return type of a method that only prints and sends nothing back?",
            ["void", "int", "string", "empty"],
            0,
            "<code>void</code> means the method returns no value. It can still perform actions such as printing.",
        ),
    },
    "collections": {
        "collections_title": "Arrays (and ArrayLists)",
        "collections_nav": "Arrays",
        "code": """public class Main {
    public static void main(String[] args) {
        int[] scores = {90, 85, 100};
        int total = 0;

        for (int score : scores) {
            total += score;
        }

        System.out.println("Total: " + total);
        System.out.println("Count: " + scores.length);
    }
}""",
        "output": """Total: 275
Count: 3""",
        "explain": "A Java array has a fixed length. The enhanced for loop visits each score. <code>length</code> is a property of the array, not a method, so there are no parentheses after it.",
        "warn": "Arrays start at 0 and check bounds at runtime. Reading an invalid index throws an <code>ArrayIndexOutOfBoundsException</code>.",
        "tip": "If the number of items can change, use an <code>ArrayList</code> from <code>java.util</code>. It can grow and shrink.",
        "quiz": q(
            "How do you get the number of items in a Java array?",
            ["scores.length", "scores.length()", "scores.size()", "count(scores)"],
            0,
            "Arrays use the <code>length</code> property. Other collections, such as <code>ArrayList</code>, use the <code>size()</code> method.",
        ),
    },
    "project": {
        "title": "Project: Score Board",
        "summary": "Build a Java score board that calculates an average with a method.",
        "goal": "Combine arrays, methods, loops and number formatting.",
        "brief": "The school coding club needs a Java program that turns four game scores into a clear summary. Calculate the best score, the average, and print a message for a strong result.",
        "steps": [
            "Create an array with four scores.",
            "Write a method that calculates the average of an array.",
            "Find the best score with a loop.",
            "Print both results and a celebratory message when the average is at least 9.",
        ],
        "code": """public class ScoreBoard {
    static double average(int[] scores) {
        int total = 0;
        for (int score : scores) {
            total += score;
        }
        return (double) total / scores.length;
    }

    public static void main(String[] args) {
        int[] scores = {9, 8, 10, 10};
        int best = scores[0];

        for (int score : scores) {
            if (score > best) {
                best = score;
            }
        }

        double avg = average(scores);
        System.out.println("Best: " + best);
        System.out.printf("Average: %.2f%n", avg);

        if (avg >= 9) {
            System.out.println("Superstar status!");
        }
    }
}""",
        "output": """Best: 10
Average: 9.25
Superstar status!""",
        "explain": "The method packages the average calculation. The cast <code>(double)</code> keeps decimal places during division. <code>printf</code> formats the average, and the final if turns the number into a message.",
        "extras": [
            "Add a method that returns the lowest score.",
            "Store names alongside scores in two arrays and print a leaderboard.",
            "Ask the user for scores with a <code>Scanner</code>.",
        ],
        "code_title": "score board",
    },
}
