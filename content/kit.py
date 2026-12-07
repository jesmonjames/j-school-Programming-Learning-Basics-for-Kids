"""Small content helpers used by the jSchools build.

Each block is a plain dictionary so content files stay easy to read and edit.
"""


def lead(text):
    return {"type": "lead", "text": text}


def h2(text):
    return {"type": "h2", "text": text}


def h3(text):
    return {"type": "h3", "text": text}


def p(text):
    return {"type": "p", "text": text}


def ul(items):
    return {"type": "list", "items": items}


def steps(items):
    return {"type": "steps", "items": items}


def checklist(items):
    return {"type": "checklist", "items": items}


def idea(title, text):
    return {"type": "callout", "kind": "idea", "title": title, "text": text}


def tip(title, text):
    return {"type": "callout", "kind": "tip", "title": title, "text": text}


def warn(title, text):
    return {"type": "callout", "kind": "warn", "title": title, "text": text}


def fun(title, text):
    return {"type": "callout", "kind": "fun", "title": title, "text": text}


def challenge(title, text):
    return {"type": "callout", "kind": "challenge", "title": title, "text": text}


def code(language, source, output=None, title=None):
    return {
        "type": "code",
        "language": language,
        "source": source.strip("\n"),
        "output": output.strip("\n") if output else None,
        "title": title,
    }


def table(headers, rows):
    return {"type": "table", "headers": headers, "rows": rows}


def preview(html, title="Live preview", height=260):
    return {"type": "preview", "html": html, "title": title, "height": height}


def raw(html):
    return {"type": "raw", "html": html}


def q(question, options, answer, explain):
    return {
        "question": question,
        "options": options,
        "answer": answer,
        "explain": explain,
    }


def lesson(slug, nav, title, summary, goal, body, quiz, minutes=5):
    return {
        "slug": slug,
        "nav": nav,
        "title": title,
        "summary": summary,
        "goal": goal,
        "minutes": minutes,
        "body": body,
        "quiz": quiz,
    }
