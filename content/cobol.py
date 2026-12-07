"""COBOL course content (custom lesson set)."""

from .kit import (
    lead, h2, p, ul, steps, checklist, idea, tip, warn, fun, challenge,
    code, table, q, lesson,
)

HELLO_CODE = """       IDENTIFICATION DIVISION.
       PROGRAM-ID. HELLO.
       PROCEDURE DIVISION.
           DISPLAY "Hello, world!".
           STOP RUN."""

HELLO_OUTPUT = "Hello, world!"

LANGUAGE = {
    "slug": "cobol",
    "name": "COBOL",
    "monogram": "Cb",
    "code_label": "COBOL",
    "category": "data",
    "accent": "#176b56",
    "soft": "#e2f7ef",
    "tagline": "The English-like language that still runs the world's banks.",
    "summary": "COBOL has processed business data since 1959 and still keeps banks, airlines and governments moving.",
    "description": "COBOL stands for Common Business-Oriented Language. It was designed so business people could read the code almost like English. That readability helped it survive: enormous amounts of banking, insurance and airline software still run on COBOL today. Learning it is a peek into computing history — and a genuinely useful skill in the business world.",
    "age": "12+",
    "file_ext": ".cob",
    "setup_label": "GnuCOBOL or an online COBOL compiler",
    "superpower": "business records, reports, banking systems and mainframe data",
    "used_for": [
        "Processing bank accounts and transactions.",
        "Generating huge business reports.",
        "Keeping airline and insurance systems running.",
        "Maintaining and modernising important old systems.",
    ],
    "why": [
        "It is a living piece of computing history.",
        "Its English-like structure is unusual and readable.",
        "Businesses still need people who understand it.",
    ],
    "fun_fact": "COBOL was created in 1959 by a committee, with Grace Hopper as a major influence. More than six decades later, many ATMs and banking systems still rely on it.",
    "hello": {
        "code": HELLO_CODE,
        "output": HELLO_OUTPUT,
    },
    "lessons": [
        lesson(
            "intro",
            "Welcome",
            "What is COBOL?",
            "Meet the business language that refuses to retire.",
            "Understand what COBOL is, why it still matters, and how it differs from modern languages.",
            [
                lead("COBOL is one of the oldest programming languages still in daily use. It was built for business records, and it has been doing that job since 1959."),
                idea("Code that reads like a memo", "COBOL statements are intentionally wordy. Instead of cryptic symbols, you find phrases such as DISPLAY, MOVE and COMPUTE. The goal was for business people to follow the logic."),
                h2("A language built for business"),
                p("After computers arrived, companies needed a reliable way to handle payroll, inventory, insurance and banking records. COBOL was designed for exactly those jobs. It works with fixed-length records and carefully described data fields, which suited the big mainframe computers of the time."),
                fun("Still on the job", "COBOL programs still process a huge share of financial transactions. When you use an ATM or book a flight, there is a real chance COBOL is somewhere in the chain."),
                h2("Your first COBOL program"),
                code("COBOL", HELLO_CODE, HELLO_OUTPUT, "hello · COBOL"),
                p("Even this tiny program has named sections called divisions. Think of them as labelled parts of a form: who the program is, what data it uses, and what steps it performs."),
                tip("Try a browser playground", "COBOL needs a compiler, so an online COBOL playground is the fastest way to experiment. GnuCOBOL is a free compiler for your own computer."),
                challenge("Read like English", "Look at the program and find the instruction that displays text. Then find the instruction that tells the program to stop."),
            ],
            [
                q("What was COBOL designed for?", ["Business data processing", "3D video games", "Styling websites", "Phone apps"], 0, "COBOL was created for business records such as payroll, banking and insurance data."),
                q("Why is COBOL code often easy to read?", ["It uses English-like words and statements", "It contains no punctuation at all", "It is written in pictures", "It only allows one instruction per file"], 0, "COBOL uses wordy statements such as DISPLAY and COMPUTE so business readers could follow the logic."),
            ],
        ),
        lesson(
            "first-program",
            "First program",
            "Your first COBOL program",
            "Run a complete program and meet the four divisions.",
            "Write, compile and understand a small COBOL program.",
            [
                lead("COBOL programs are organised into divisions. Each division has a clear job, like sections of a very formal letter."),
                idea("A program with departments", "The IDENTIFICATION division introduces the program. ENVIRONMENT describes the computer environment. DATA describes the values. PROCEDURE contains the instructions. Simple programs can skip the environment division."),
                h2("Set up your compiler"),
                p("Install GnuCOBOL (the command is often called <code>cobc</code>), or use an online COBOL compiler. Save your source file as hello.cob."),
                steps([
                    "Create a file called hello.cob.",
                    "Type the program exactly as shown, keeping the indentation.",
                    "Compile with `cobc -x hello.cob`.",
                    "Run the resulting program with `./hello` (or `hello.exe` on Windows).",
                ]),
                h2("The program"),
                code("COBOL", HELLO_CODE, None, "hello.cob"),
                h2("What each line does"),
                ul([
                    "<code>IDENTIFICATION DIVISION.</code> starts the part that names the program.",
                    "<code>PROGRAM-ID. HELLO.</code> gives this program the name HELLO.",
                    "<code>PROCEDURE DIVISION.</code> starts the instructions.",
                    "<code>DISPLAY</code> prints text to the screen.",
                    "<code>STOP RUN.</code> ends the program.",
                ]),
                p("In COBOL, a period ends a sentence. The name HELLO is not in quotes because it is an identifier, not text. The greeting is in quotes because it is a literal string."),
                warn("Line positions matter in classic COBOL", "Traditional COBOL source uses fixed columns: blank columns on the left, code in the middle, and space for comments on the right. Modern GnuCOBOL can also use free format, but keeping your code lined up is a good habit."),
                tip("Names are not case-sensitive", "PROGRAM-ID and program-id mean the same thing in COBOL. Many examples use uppercase because that was traditional on mainframes."),
                challenge("Change the greeting", "Change the DISPLAY text to a message of your own, recompile and run it. Then add a second DISPLAY line."),
            ],
            [
                q("Which division contains the actions the program performs?", ["PROCEDURE DIVISION", "IDENTIFICATION DIVISION", "DATA DIVISION", "ENVIRONMENT DIVISION"], 0, "The PROCEDURE DIVISION contains the executable statements such as DISPLAY."),
                q("What ends a COBOL sentence?", ["A period", "A semicolon", "A curly brace", "The word END"], 0, "COBOL uses periods to terminate sentences. Scope terminators such as END-IF handle blocks inside a sentence."),
            ],
            minutes=6,
        ),
        lesson(
            "variables",
            "Variables",
            "Data fields and PIC clauses",
            "Describe storage precisely with COBOL data fields.",
            "Use WORKING-STORAGE and picture clauses to store text and numbers.",
            [
                lead("COBOL cares a lot about the exact shape of data. Every field gets a picture clause that says how many characters it holds and what kind they are."),
                idea("A form with boxes", "Imagine a paper form with boxes for a name, age and ticket count. PIC X(4) means four character boxes. PIC 99 means exactly two digits. The data always occupies that much space."),
                h2("Describe and use fields"),
                code(
                    "COBOL",
                    """       IDENTIFICATION DIVISION.
       PROGRAM-ID. PROFILE.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01 WS-NAME PIC X(4) VALUE "MAYA".
       01 WS-AGE PIC 99 VALUE 11.
       01 WS-TICKETS PIC 999 VALUE 125.
       PROCEDURE DIVISION.
           DISPLAY "HI, " WS-NAME.
           DISPLAY "AGE: " WS-AGE.
           DISPLAY "TICKETS: " WS-TICKETS.
           STOP RUN.""",
                    """HI, MAYA
AGE: 11
TICKETS: 125""",
                    "fields in WORKING-STORAGE",
                ),
                p("WORKING-STORAGE is a section for values the program needs while it runs. The 01 level names the whole field. VALUE gives it a starting value. DISPLAY can show text literals and fields together."),
                h2("Common picture clauses"),
                table(
                    ["PIC clause", "Stores", "Example"],
                    [
                        ("X(n)", "Any characters, often text", "X(10) holds a ten-character name"),
                        ("9(n)", "Exactly n digits", "9(3) holds 000–999"),
                        ("A(n)", "Letters and spaces", "A(5) holds a first name"),
                        ("9V99", "A number with implied decimals", "1.50 stored as 150 with V"),
                    ],
                ),
                warn("Text fields are padded", "A field declared as PIC X(10) always takes ten characters. A shorter name is padded with spaces on the right. That is why trimming is often useful when displaying text."),
                tip("Give every field enough room", "A PIC 99 field cannot store 100. Choose the number of digits from the largest value the field might hold, not just the first value you try."),
                challenge("Make a player card", "Create fields for a gamer tag, level number and coin count. Display a two-line player card with all three values."),
            ],
            [
                q("Which PIC clause is suitable for a person's name?", ["X(20)", "9(2)", "9V99", "A1"], 0, "Names can contain many characters, so a PIC X(n) field is the usual choice. It can hold letters, spaces and other characters."),
                q("How many digits fit in PIC 9(3)?", ["Three", "One", "Two", "Unlimited"], 0, "PIC 9(3) means exactly three numeric digits, so it can hold values from 000 to 999."),
            ],
        ),
        lesson(
            "decisions",
            "Decisions",
            "Making choices with IF",
            "Let COBOL programs choose what to do next.",
            "Use IF, ELSE and END-IF to branch on a condition.",
            [
                lead("COBOL decisions read almost like English: IF the score is at least 90 THEN display a gold star."),
                idea("A fork in the road", "The condition is tested once. If it is true, the THEN branch runs. Otherwise the ELSE branch runs. Only one path continues."),
                h2("A score decision"),
                code(
                    "COBOL",
                    """       IDENTIFICATION DIVISION.
       PROGRAM-ID. DECIDE.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01 WS-SCORE PIC 99 VALUE 85.
       PROCEDURE DIVISION.
           IF WS-SCORE >= 90 THEN
               DISPLAY "GOLD STAR!"
           ELSE
               IF WS-SCORE >= 80 THEN
                   DISPLAY "GREAT JOB!"
               ELSE
                   DISPLAY "KEEP PRACTISING!"
               END-IF
           END-IF.
           STOP RUN.""",
                    "GREAT JOB!",
                    "nested IF statements",
                ),
                p("The outer IF checks the highest band. The inner IF handles the remaining possibilities. Every IF is closed with END-IF, and the whole sentence ends with one period."),
                h2("Understanding the condition"),
                ul([
                    "<code>=</code> tests equality.",
                    "<code>&gt;=</code> and <code>&lt;=</code> test ranges.",
                    "<code>NOT =</code> means 'is not equal to'.",
                    "<code>AND</code> and <code>OR</code> combine conditions, just like in English.",
                ]),
                p("For many fixed choices, COBOL's <code>EVALUATE</code> statement works like a switch. It can be tidier than deeply nested IFs once you have lots of options."),
                warn("Match every IF with an END-IF", "Forgetting END-IF can make the compiler confused about where a branch ends. The final period closes the whole sentence; END-IF closes each decision block."),
                tip("Read the condition out loud", "<code>IF WS-SCORE &gt;= 90</code> reads as 'if working-storage score is greater than or equal to 90'. That simple habit prevents many mistakes."),
                challenge("Make three bands", "Change the score values and test the program with 95, 85 and 60. Then add a fourth band for scores below 50."),
            ],
            [
                q("Which statement starts a decision in COBOL?", ["IF", "WHEN", "CHOOSE", "PERFORM"], 0, "COBOL uses IF for conditional decisions. WHEN belongs to EVALUATE."),
                q("What closes an IF block?", ["END-IF", "END-PROCEDURE", "STOP RUN", "ELSE"], 0, "END-IF marks the end of the IF statement's scope. A period ends the complete sentence."),
            ],
        ),
        lesson(
            "loops",
            "Loops",
            "Repeating with PERFORM",
            "Repeat instructions with controlled loops.",
            "Use PERFORM VARYING and PERFORM TIMES to repeat work.",
            [
                lead("COBOL repeats actions with PERFORM. You can run a block a fixed number of times, or vary a counter until a condition is reached."),
                idea("A counting machine", "PERFORM VARYING sets a counter, changes it after each pass, and stops when the condition becomes true. It is COBOL's version of a counting loop."),
                h2("Count to three"),
                code(
                    "COBOL",
                    """       IDENTIFICATION DIVISION.
       PROGRAM-ID. LAPS.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01 WS-LAP PIC 9 VALUE 1.
       PROCEDURE DIVISION.
           PERFORM VARYING WS-LAP FROM 1 BY 1
               UNTIL WS-LAP > 3
               DISPLAY "LAP " WS-LAP
           END-PERFORM.
           STOP RUN.""",
                    """LAP 1
LAP 2
LAP 3""",
                    "PERFORM VARYING",
                ),
                p("The counter starts at 1, increases by 1 after every pass, and stops when it is greater than 3. <code>END-PERFORM</code> closes the repeated block."),
                h2("Other useful forms"),
                ul([
                    "<code>PERFORM 5 TIMES ... END-PERFORM</code> repeats a block exactly five times.",
                    "<code>PERFORM UNTIL condition ... END-PERFORM</code> repeats while a condition is false.",
                    "<code>PERFORM paragraph-name</code> runs a named paragraph, which you will meet next.",
                ]),
                warn("The counter needs enough digits", "A PIC 9 counter can only hold 0–9. If your loop goes beyond 9, declare PIC 99 or larger, or the counter can wrap around unexpectedly."),
                tip("Choose clear counter names", "WS-LAP is easier to understand than WS-I in a real program. Short names like I are fine only for tiny loops where their meaning is obvious."),
                challenge("Countdown", "Change the loop to count down from 5 to 1. You will need to change the start, the BY value and the stopping condition."),
            ],
            [
                q("What does PERFORM VARYING do?", ["Repeats a block while changing a counter", "Sorts the data", "Declares a variable", "Ends the program"], 0, "PERFORM VARYING runs a block repeatedly, updating a counter and testing an UNTIL condition."),
                q("Which keyword introduces the stopping condition?", ["UNTIL", "WHEN", "STOP", "LIMIT"], 0, "UNTIL states when the repeated block should stop."),
            ],
        ),
        lesson(
            "paragraphs",
            "Paragraphs",
            "Named paragraphs",
            "Give a block of COBOL a name you can perform.",
            "Write paragraphs and reuse them as named routines.",
            [
                lead("COBOL groups reusable instructions into paragraphs. You give a paragraph a name, then PERFORM it whenever you want those instructions to run."),
                idea("A named routine", "Think of a paragraph as a mini-program inside your program. It has a name, can use the shared values in WORKING-STORAGE, and returns control when it reaches the next paragraph or the end of its statements."),
                h2("Make and perform paragraphs"),
                code(
                    "COBOL",
                    """       IDENTIFICATION DIVISION.
       PROGRAM-ID. PARAGRAPHS.
       PROCEDURE DIVISION.
           PERFORM GREET
           PERFORM CHEER
           STOP RUN.
       GREET.
           DISPLAY "HELLO, CODER!".
       CHEER.
           DISPLAY "YOU'VE GOT THIS!".""",
                    """HELLO, CODER!
YOU'VE GOT THIS!""",
                    "two named paragraphs",
                ),
                p("The main flow performs GREET, then CHEER, then stops. The paragraphs appear below because they are named blocks. Without the PERFORM statements, they would not run."),
                p("COBOL paragraphs do not take parameters the way modern functions do. They share the program's data fields, which you can read and change inside the paragraph. A separate program can be called with <code>CALL</code> when you need a bigger boundary."),
                warn("Watch the flow", "COBOL can fall through from one paragraph into the next if control reaches it. Use PERFORM for intentional reuse, and STOP RUN when the program should finish."),
                tip("Name paragraphs like actions", "GREET, PRINT-TOTAL or CALCULATE-AVERAGE tells the reader what happens. A name like DO-STUFF tells them almost nothing."),
                challenge("Add a third paragraph", "Write a paragraph called SHOW-DATE that displays a made-up date. Perform it after CHEER."),
            ],
            [
                q("Which statement runs a named paragraph?", ["PERFORM", "CALL-ROUTINE", "RUN", "EXECUTE"], 0, "PERFORM runs a paragraph inside the current program. CALL is used to run a separate program."),
                q("How do COBOL paragraphs usually share data?", ["Through fields in WORKING-STORAGE", "By returning a value with RETURN", "Through command-line arguments only", "They cannot share data"], 0, "Paragraphs use the program's declared data fields, including WORKING-STORAGE values."),
            ],
        ),
        lesson(
            "tables",
            "Tables",
            "Tables and OCCURS",
            "Store many values under one field name.",
            "Use OCCURS to create a table and subscripts to access its items.",
            [
                lead("COBOL calls arrays tables. A table repeats a group of fields a set number of times, and each item is reached with a subscript."),
                idea("A numbered set of cubbies", "One field name describes the whole table. A subscript in parentheses chooses one cubby. Unlike most modern languages, COBOL tables usually start at position 1, not 0."),
                h2("Build a score table"),
                code(
                    "COBOL",
                    """       IDENTIFICATION DIVISION.
       PROGRAM-ID. SCORE-TABLE.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01 WS-SCORES.
          05 WS-SCORE PIC 99 OCCURS 3 TIMES.
       01 WS-I PIC 9.
       PROCEDURE DIVISION.
           MOVE 90 TO WS-SCORE(1).
           MOVE 85 TO WS-SCORE(2).
           MOVE 95 TO WS-SCORE(3).
           PERFORM VARYING WS-I FROM 1 BY 1
               UNTIL WS-I > 3
               DISPLAY "SCORE " WS-I ": " WS-SCORE(WS-I)
           END-PERFORM.
           STOP RUN.""",
                    """SCORE 1: 90
SCORE 2: 85
SCORE 3: 95""",
                    "an OCCURS table",
                ),
                p("The group item WS-SCORES contains one repeated field, WS-SCORE, three times. <code>OCCURS 3 TIMES</code> creates the three entries. A subscript such as <code>WS-SCORE(2)</code> selects the second one."),
                warn("COBOL subscripts start at 1", "The first item is table(1), not table(0). Modern COBOL can support other indexing styles, but the classic table starts at one."),
                tip("Loop with the table size", "Keep the number of repeats in one place. If you later change OCCURS 3 TIMES to OCCURS 5 TIMES, update the loop limit too."),
                challenge("Add a fourth score", "Change the table to hold four scores, add the new MOVE, and update the loop. Then calculate and display the total."),
            ],
            [
                q("What does OCCURS 3 TIMES mean?", ["The field repeats three times", "The program runs three times", "The table has three columns only", "The first index is 3"], 0, "OCCURS defines a repeated field, creating a table with three entries."),
                q("Which subscript selects the first item in a classic COBOL table?", ["1", "0", "A", "-1"], 0, "Traditional COBOL table subscripts start at 1. The first item is table(1)."),
            ],
        ),
        lesson(
            "project",
            "Project",
            "Project: Score Summary",
            "Build a COBOL report that totals a table of scores and reacts to the average.",
            "Combine tables, PERFORM, COMPUTE and IF in a complete program.",
            [
                lead("Time for a classic business-style report. This program stores three scores, totals them, calculates the average, and prints a message based on the result."),
                idea("Accumulate, calculate, decide", "Business programs often follow this shape: gather values, accumulate a total, calculate a summary, then make a decision. Our project uses all four ideas."),
                h2("Your mission"),
                checklist([
                    "Create a table of three scores with OCCURS.",
                    "Load each score with MOVE.",
                    "Use PERFORM VARYING to add every score to the total.",
                    "Compute the average, then display total and average.",
                    "Use IF to print a message when the average is at least 90.",
                ]),
                h2("The program"),
                code(
                    "COBOL",
                    """       IDENTIFICATION DIVISION.
       PROGRAM-ID. SCORE-SUMMARY.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01 WS-SCORES.
          05 WS-SCORE PIC 99 OCCURS 3 TIMES.
       01 WS-I PIC 9.
       01 WS-TOTAL PIC 999 VALUE ZERO.
       01 WS-AVG PIC 99.
       PROCEDURE DIVISION.
           MOVE 90 TO WS-SCORE(1).
           MOVE 85 TO WS-SCORE(2).
           MOVE 95 TO WS-SCORE(3).
           PERFORM VARYING WS-I FROM 1 BY 1
               UNTIL WS-I > 3
               ADD WS-SCORE(WS-I) TO WS-TOTAL
           END-PERFORM.
           COMPUTE WS-AVG = WS-TOTAL / 3.
           DISPLAY "TOTAL: " WS-TOTAL.
           DISPLAY "AVERAGE: " WS-AVG.
           IF WS-AVG >= 90 THEN
               DISPLAY "SUPERSTAR STATUS!"
           ELSE
               DISPLAY "KEEP PRACTISING!"
           END-IF.
           STOP RUN.""",
                    """TOTAL: 270
AVERAGE: 90
SUPERSTAR STATUS!""",
                    "score summary",
                ),
                p("The loop adds each score to WS-TOTAL. COMPUTE divides the total by the number of scores. The IF turns the average into a friendly status message. Notice how the table and loop work together."),
                warn("Integer division can surprise you", "With PIC 99 fields, COBOL stores whole numbers unless you declare decimal places. If the average were 89.33, a PIC 99 field would not keep the fractional part."),
                h2("Level up"),
                ul([
                    "Change the scores to 95, 92 and 98 and rerun the report.",
                    "Add a fourth score and update both OCCURS and the loop limit.",
                    "Declare a decimal average with PIC 99V99 and display it.",
                    "Print the highest score alongside the average.",
                ]),
                fun("You did it!", "You can now write a complete COBOL program with data division, tables, loops, arithmetic and decisions — the shape of many real business reports."),
            ],
            [
                q("Which statement calculates the average?", ["COMPUTE", "DISPLAY", "PERFORM", "MOVE"], 0, "<code>COMPUTE</code> performs arithmetic and stores the result in a field."),
                q("Why must the loop limit match the table size?", ["To process every item without reading past the table", "To make the program run faster", "Because PERFORM requires a limit of 3", "To make DISPLAY work"], 0, "The loop should visit each valid subscript. A larger limit could read entries that do not exist."),
            ],
            minutes=9,
        ),
    ],
}
