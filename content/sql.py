"""SQL course content (custom lesson set)."""

from .kit import (
    lead, h2, p, ul, steps, checklist, idea, tip, warn, fun, challenge,
    code, table, q, lesson,
)

LANGUAGE = {
    "slug": "sql",
    "name": "SQL",
    "monogram": "SQL",
    "code_label": "SQL",
    "category": "data",
    "accent": "#0b7a8c",
    "soft": "#e1f7f7",
    "tagline": "Ask questions. Get answers from data.",
    "summary": "SQL is the language of databases. It finds, sorts and summarises information hidden inside tables.",
    "description": "SQL (say \"ess-cue-ell\" or \"sequel\") is a query language designed for working with relational databases. Instead of writing step-by-step instructions, you describe the result you want. Apps use SQL behind the scenes to remember users, scores, orders and messages.",
    "age": "10+",
    "file_ext": ".sql",
    "setup_label": "A free SQL editor or online database",
    "superpower": "searching, sorting, summarising and connecting stored data",
    "used_for": [
        "Storing user profiles and game scores.",
        "Answering questions about school or business data.",
        "Powering the back end of websites and apps.",
        "Creating reports with totals, averages and rankings.",
    ],
    "why": [
        "One query can search thousands of rows instantly.",
        "It is used in almost every app that stores data.",
        "The results read like clear, useful answers.",
    ],
    "fun_fact": "SQL was invented at IBM in the 1970s. Its original name was SEQUEL, but a trademark clash shortened it to SQL. The language has outlasted most of the software from that decade.",
    "hello": {
        "code": "SELECT 'Hello, world!' AS greeting;",
        "output": "Hello, world!",
    },
    "lessons": [
        lesson(
            "intro",
            "Welcome",
            "What is a database?",
            "Meet tables, rows, columns and the language that asks them questions.",
            "Understand how relational data is organised and what SQL is for.",
            [
                lead("A database is an organised place to store information. SQL is the language we use to ask that information questions."),
                idea("A table is like a spreadsheet", "Rows are individual records — one student each. Columns are the fields every record has, such as name, age or score. SQL searches across many rows without you opening each one."),
                h2("Meet the students table"),
                p("Every query in this course uses this friendly practice table:"),
                table(
                    ["id", "name", "age", "house", "points"],
                    [
                        ("1", "Maya", "11", "Comet", "120"),
                        ("2", "Leo", "10", "Rocket", "95"),
                        ("3", "Ada", "12", "Comet", "150"),
                        ("4", "Sam", "11", "Nova", "80"),
                        ("5", "Zoe", "10", "Rocket", "110"),
                    ],
                ),
                p("Each row represents one student. Each column holds one kind of information. The <code>id</code> column is a unique number that identifies a row."),
                h2("Your first query"),
                code(
                    "SQL",
                    """SELECT name, points
FROM students;""",
                    """name  | points
Maya  | 120
Leo   | 95
Ada   | 150
Sam   | 80
Zoe   | 110""",
                    "select two columns",
                ),
                p("A query is a question. <code>SELECT</code> chooses the columns, and <code>FROM</code> says which table to look in. The semicolon marks the end of the statement."),
                fun("SQL is not quite a programming language", "SQL is a declarative query language. You describe what you want, and the database decides how to find it. That is very different from writing every step yourself in Python or C."),
                tip("Use a playground", "You can practise in DB Browser for SQLite, an online SQL playground, or any database tool your grown-up can install. The examples use common standard SQL."),
                challenge("Read the table", "Without writing a query, work out which student has the highest points and how many students are in the Comet house."),
            ],
            [
                q("What does a row usually represent in a database table?", ["One record, such as one student", "One column name", "A whole database", "A programming language"], 0, "Each row is one record. In the students table, one row represents one student."),
                q("What is SQL mainly used for?", ["Querying and changing data in relational databases", "Styling web pages", "Creating 3D game graphics", "Replacing the operating system"], 0, "SQL is a query language for relational data — selecting, filtering, changing and summarising it."),
            ],
        ),
        lesson(
            "select",
            "SELECT",
            "Choosing columns with SELECT",
            "Ask for exactly the information you need.",
            "Use SELECT, aliases and basic expressions to shape a result.",
            [
                lead("The most common SQL question is simple: show me some columns from a table. SELECT is how you ask."),
                idea("You are making a request, not giving orders", "SQL reads like a sentence. SELECT name FROM students means 'give me the name column from the students table'."),
                h2("Pick columns"),
                code(
                    "SQL",
                    """SELECT name, age
FROM students;""",
                    """name | age
Maya | 11
Leo  | 10
Ada  | 12
Sam  | 11
Zoe  | 10""",
                    "choose two columns",
                ),
                p("Listing columns explicitly keeps results focused. <code>SELECT *</code> returns every column, which is handy while exploring but can fetch far more data than you need."),
                h2("Rename and calculate"),
                code(
                    "SQL",
                    """SELECT name AS player,
       points + 10 AS bonus_points
FROM students;""",
                    """player | bonus_points
Maya   | 130
Leo    | 105
Ada    | 160
Sam    | 90
Zoe    | 120""",
                    "aliases and expressions",
                ),
                p("An alias gives a result column a friendlier name with <code>AS</code>. SQL can also calculate new values in the result without changing the stored data."),
                warn("SQL is not case-sensitive for keywords", "SELECT and select mean the same thing. Many coders use uppercase keywords and lowercase table names to make queries easier to scan."),
                tip("Explore with SELECT *", "When you meet a new table, start with <code>SELECT * FROM table_name</code> to see what columns exist. Then list only what you actually need in the final query."),
                challenge("Make a player card", "Write a query that shows each student's name and a new column called next_level equal to points plus 50."),
            ],
            [
                q("Which clause says which table to read?", ["FROM", "WHERE", "ORDER BY", "SELECT"], 0, "FROM names the table. SELECT chooses columns, but it does not identify the source table."),
                q("What does AS do in a SELECT?", ["Renames a result column with an alias", "Sorts the rows", "Deletes a row", "Creates a new table"], 0, "AS gives a column or expression a readable alias in the result."),
            ],
        ),
        lesson(
            "where",
            "WHERE",
            "Filtering rows with WHERE",
            "Find just the records that match a condition.",
            "Use comparisons, AND, OR, LIKE and IN to narrow a query.",
            [
                lead("Most tables are too big to read one row at a time. WHERE keeps only the rows that meet a condition."),
                idea("A filter for data", "Think of a search box that only shows matching items. WHERE is the database's filter. Every row is tested, and only passing rows appear."),
                h2("Compare values"),
                code(
                    "SQL",
                    """SELECT name, points
FROM students
WHERE points >= 100;""",
                    """name | points
Maya | 120
Ada  | 150
Zoe  | 110""",
                    "keep the high scores",
                ),
                p("The comparison operators include <code>=</code>, <code>!=</code>, <code>&gt;</code>, <code>&lt;</code>, <code>&gt;=</code> and <code>&lt;=</code>. Text values go in single quotes, such as <code>house = 'Comet'</code>."),
                h2("Combine conditions"),
                code(
                    "SQL",
                    """SELECT name, age, house
FROM students
WHERE house = 'Comet'
  AND age >= 12;""",
                    """name | age | house
Ada  | 12  | Comet""",
                    "two conditions at once",
                ),
                p("Use <code>AND</code> when both conditions must be true, and <code>OR</code> when at least one must be true. Parentheses can group conditions when the logic gets more complex."),
                ul([
                    "<code>LIKE 'M%'</code> finds text starting with M. <code>%</code> matches any characters.",
                    "<code>IN ('Comet', 'Nova')</code> matches a list of values.",
                    "<code>BETWEEN 90 AND 120</code> matches a range.",
                ]),
                warn("Quotes matter", "Numbers do not need quotes, but text does. <code>house = Comet</code> will usually be treated as a column name rather than the word Comet."),
                tip("Test one condition first", "Write a WHERE with one condition, check the rows, then add more conditions. Debugging a small filter is much easier than a huge one."),
                challenge("Find the Rocket coders", "Show the names and points of students in the Rocket house who have at least 100 points. Which rows survive?"),
            ],
            [
                q("Which clause filters rows?", ["WHERE", "SELECT", "FROM", "ORDER BY"], 0, "WHERE is evaluated against each row to decide whether it belongs in the result."),
                q("How would you match every student in comet or nova house?", ["WHERE house IN ('Comet', 'Nova')", "WHERE house = 'Comet' OR 'Nova'", "WHERE house LIKE Comet", "WHERE house BETWEEN Comet"], 0, "IN compares a column against a list of values. Both house names are written as quoted text values."),
            ],
        ),
        lesson(
            "sorting",
            "Sorting",
            "Sorting & limiting results",
            "Put the best results first and keep only the top few.",
            "Use ORDER BY and LIMIT to create rankings.",
            [
                lead("A useful answer is often about order: the top scores, the newest messages, the oldest students. ORDER BY sorts rows before SQL returns them."),
                idea("A leaderboard", "Sorting does not change the stored order. It arranges a copy of the result for this query only. The next query can sort by something completely different."),
                h2("Highest points first"),
                code(
                    "SQL",
                    """SELECT name, points
FROM students
ORDER BY points DESC;""",
                    """name | points
Ada  | 150
Maya | 120
Zoe  | 110
Leo  | 95
Sam  | 80""",
                    "sort from highest to lowest",
                ),
                p("<code>ASC</code> means ascending (smallest first) and is the default. <code>DESC</code> means descending (largest first). You can sort by several columns: <code>ORDER BY house ASC, points DESC</code>."),
                h2("Top three only"),
                code(
                    "SQL",
                    """SELECT name, points
FROM students
ORDER BY points DESC
LIMIT 3;""",
                    """name | points
Ada  | 150
Maya | 120
Zoe  | 110""",
                    "a top-three leaderboard",
                ),
                p("<code>LIMIT</code> is common in SQLite, MySQL and PostgreSQL. SQL Server uses <code>TOP</code> or <code>OFFSET ... FETCH</code>, and Oracle uses <code>FETCH FIRST</code>. The idea is the same even when the spelling changes."),
                warn("Sort before limiting", "LIMIT keeps whichever rows arrive first. Always sort explicitly when you want a meaningful top three. Otherwise the database may return an arbitrary set."),
                tip("Sort by more than one column", "If two students tie on points, add <code>name ASC</code> to decide which appears first. Ties can otherwise look random."),
                challenge("Build a different ranking", "Create an age leaderboard from oldest to youngest. Then show only the two youngest students."),
            ],
            [
                q("Which direction does DESC sort?", ["Largest or latest first", "Smallest first", "Random order", "Alphabetically only"], 0, "DESC stands for descending: bigger numbers appear before smaller ones, and later dates before earlier ones."),
                q("Why should you use ORDER BY with LIMIT?", ["To control which rows make it into the limited result", "To make the query longer", "To delete duplicate rows", "LIMIT requires a sort by law"], 0, "LIMIT alone does not promise a meaningful order. ORDER BY defines what 'top' means for this query."),
            ],
        ),
        lesson(
            "change-data",
            "Change data",
            "Changing data safely",
            "Add, update and remove records with care.",
            "Use INSERT, UPDATE and DELETE — and understand why WHERE protects your data.",
            [
                lead("SQL is not only for reading. It can add new records, change existing ones and remove records. That power deserves careful habits."),
                idea("Editing a table", "INSERT adds a new row. UPDATE changes values in existing rows. DELETE removes rows. All three can be dangerous if you forget to say which rows you mean."),
                h2("Add a new student"),
                code(
                    "SQL",
                    """INSERT INTO students (id, name, age, house, points)
VALUES (6, 'Nia', 11, 'Nova', 105);""",
                    "1 row inserted.",
                    "insert one row",
                ),
                p("The column list tells SQL where each value belongs. The values must match the columns in number, order and type. Text values use single quotes."),
                h2("Update a score"),
                code(
                    "SQL",
                    """UPDATE students
SET points = 130
WHERE name = 'Maya';""",
                    "1 row updated.",
                    "update one student",
                ),
                p("The WHERE clause is essential. Without it, the update would change every row's points to 130."),
                h2("Remove a record"),
                code(
                    "SQL",
                    """DELETE FROM students
WHERE name = 'Sam';""",
                    "1 row deleted.",
                    "delete one row",
                ),
                warn("Never UPDATE or DELETE without WHERE unless you truly mean it", "A missing WHERE clause can change or erase every record in the table. In real projects, make a backup or test with a SELECT first."),
                tip("Preview with SELECT", "Before updating or deleting, run <code>SELECT * FROM students WHERE ...</code> using the same condition. Check the rows, then reuse that condition in the change statement."),
                challenge("Make a correction", "Add a new student, change their points, and then delete them. After each statement, run a SELECT to confirm the table looks as expected."),
            ],
            [
                q("Which statement adds a new row?", ["INSERT", "UPDATE", "DELETE", "SELECT"], 0, "INSERT adds rows. UPDATE changes existing rows, and DELETE removes them."),
                q("What happens if you run DELETE FROM students without a WHERE clause?", ["Every row in the table is deleted", "Only the first row is deleted", "Nothing happens", "The table is renamed"], 0, "Without a filter, DELETE applies to all rows. WHERE is what limits the statement to specific records."),
            ],
        ),
        lesson(
            "aggregates",
            "Summaries",
            "Counting & summarising",
            "Turn many rows into useful totals and averages.",
            "Use COUNT, SUM and AVG with GROUP BY to make data summaries.",
            [
                lead("Sometimes you do not want a list of rows. You want the answer to a question: how many students? What is the average score? Which house is leading?"),
                idea("A calculator for rows", "Aggregate functions take many rows and return one value. COUNT counts them, SUM adds numbers, and AVG calculates the mean."),
                h2("Whole-table totals"),
                code(
                    "SQL",
                    """SELECT COUNT(*) AS student_count,
       SUM(points) AS total_points,
       AVG(points) AS average_points
FROM students;""",
                    """student_count | total_points | average_points
5             | 555          | 111.0""",
                    "summarise the whole table",
                ),
                p("These functions work across all rows returned by the query. The database calculates the answer, not your brain — which is rather the point."),
                h2("Group by house"),
                code(
                    "SQL",
                    """SELECT house,
       COUNT(*) AS coders,
       SUM(points) AS total
FROM students
GROUP BY house;""",
                    """house  | coders | total
Comet  | 2      | 270
Nova   | 1      | 80
Rocket | 2      | 205""",
                    "one summary row per house",
                ),
                p("<code>GROUP BY house</code> creates a group for each distinct house value. Each group then becomes one row in the result."),
                code(
                    "SQL",
                    """SELECT house, SUM(points) AS total
FROM students
GROUP BY house
HAVING SUM(points) >= 250
ORDER BY total DESC;""",
                    """house | total
Comet | 270""",
                    "filter whole groups with HAVING",
                ),
                warn("WHERE filters rows; HAVING filters groups", "Use WHERE before grouping to remove individual rows. Use HAVING after grouping to keep or remove complete groups. Mixing them up is a common SQL mistake."),
                tip("Give calculations a name", "Aliases such as total or average make result tables much easier to read, especially when a spreadsheet or report uses the query."),
                challenge("Average by house", "Write a query that shows each house and its average points, sorted from highest average to lowest."),
            ],
            [
                q("Which function counts rows?", ["COUNT", "SUM", "AVG", "GROUP"], 0, "COUNT counts rows or non-null values. SUM adds numeric values."),
                q("What does GROUP BY do?", ["Combines rows with the same value into summary groups", "Sorts every row alphabetically", "Deletes duplicate records", "Creates a new table"], 0, "GROUP BY gathers rows that share a value so aggregate functions can work on each group."),
            ],
        ),
        lesson(
            "joins",
            "Joins",
            "Joining tables",
            "Connect related tables to tell a richer story.",
            "Use INNER JOIN to combine rows from two tables using a shared value.",
            [
                lead("Real databases split information between tables to avoid repetition. Joins let you bring related tables back together for a query."),
                idea("Two tables, one conversation", "The students table knows each student's house. A second houses table can store the house colour and motto. A join links them on the shared house name."),
                h2("Meet the houses table"),
                table(
                    ["name", "colour", "motto"],
                    [
                        ("Comet", "Gold", "Aim high"),
                        ("Rocket", "Red", "Go further"),
                        ("Nova", "Blue", "Shine bright"),
                    ],
                ),
                p("The <code>house</code> column in students matches the <code>name</code> column in houses. That shared value is the bridge."),
                h2("Join students to their house colour"),
                code(
                    "SQL",
                    """SELECT students.name,
       students.points,
       houses.colour
FROM students
INNER JOIN houses
  ON students.house = houses.name
ORDER BY students.points DESC;""",
                    """name | points | colour
Ada  | 150    | Gold
Maya | 120    | Gold
Zoe  | 110    | Red
Leo  | 95     | Red
Sam  | 80     | Blue""",
                    "join two tables",
                ),
                p("<code>INNER JOIN</code> keeps only rows where the join condition finds a match in both tables. The ON clause says how to match them."),
                p("Table aliases make joins shorter: <code>FROM students s INNER JOIN houses h ON s.house = h.name</code>. Then use <code>s.name</code> and <code>h.colour</code>."),
                warn("Watch for ambiguous column names", "If both tables have a column called name, SQL may not know which one you mean. Add the table name or alias: <code>students.name</code>."),
                tip("Join, then group", "Joins and aggregates work beautifully together. Join the house colour, then GROUP BY it to build a colourful leaderboard."),
                challenge("Add the motto", "Change the join query to show each student's name, points, house colour and motto. Keep the sort by points."),
            ],
            [
                q("What does INNER JOIN do?", ["Returns rows where the join condition matches in both tables", "Deletes rows from both tables", "Copies one table into another", "Sorts a single table"], 0, "INNER JOIN combines related rows from two tables, keeping only pairs that satisfy the ON condition."),
                q("What is the ON clause used for?", ["Describing how rows in the two tables relate", "Choosing the output columns", "Filtering groups", "Naming the database"], 0, "ON tells the join which values must match — for example, <code>students.house = houses.name</code>."),
            ],
        ),
        lesson(
            "project",
            "Project",
            "Project: House Cup Report",
            "Build a colourful report that crowns the leading house.",
            "Combine joins, filters, aggregates and sorting in one complete query.",
            [
                lead("The House Cup needs a report: every house, how many coders it has, its total points and its motto, sorted from strongest to weakest."),
                idea("A project is several small queries in a trench coat", "Build the report in pieces. Start with the join, add the grouping, add the totals, then sort. Each piece can be tested before the next is added."),
                h2("Your mission"),
                checklist([
                    "Join students to houses so the motto and colour are available.",
                    "Group the rows by house.",
                    "Count the coders in each house.",
                    "Add up the points in each house.",
                    "Sort the houses from highest total to lowest.",
                ]),
                h2("The query"),
                code(
                    "SQL",
                    """SELECT h.name AS house,
       h.motto,
       COUNT(*) AS coders,
       SUM(s.points) AS total_points,
       ROUND(AVG(s.points), 1) AS average_points
FROM students AS s
INNER JOIN houses AS h
  ON s.house = h.name
GROUP BY h.name, h.motto
ORDER BY total_points DESC;""",
                    """house  | motto       | coders | total_points | average_points
Comet  | Aim high    | 2      | 270          | 135.0
Rocket | Go further  | 2      | 205          | 102.5
Nova   | Shine bright| 1      | 80           | 80.0""",
                    "house cup report",
                ),
                p("The join makes the motto available. GROUP BY creates one row per house. The aggregate functions count and add within each group. ORDER BY turns the report into a ranking."),
                h2("Level up"),
                ul([
                    "Add a HAVING clause that shows only houses with at least two coders.",
                    "Calculate the gap between each house total and the leading total.",
                    "Add a new house row and a new student, then run the report again.",
                    "Write a second query that lists the top-scoring coder in each house.",
                ]),
                warn("GROUP BY needs every non-aggregated column", "If you select h.motto but do not group by it, some databases will complain. Others may allow it with surprising results. Include it in GROUP BY."),
                fun("You did it!", "You can now turn several related tables into a clear, sorted summary — the same kind of query that powers real dashboards and leaderboards."),
            ],
            [
                q("Which clause creates one row per house in the report?", ["GROUP BY h.name", "ORDER BY total_points", "WHERE h.name", "SELECT h.name"], 0, "GROUP BY collects the joined rows into one group per house so the aggregate functions can summarise each group."),
                q("Why is the students table aliased as s?", ["To make columns shorter and clearer to reference", "Because SQL requires single-letter aliases", "To delete the students table", "To sort the table"], 0, "Aliases such as <code>s</code> and <code>h</code> shorten qualified column names and make the join easier to read."),
            ],
            minutes=9,
        ),
    ],
}
