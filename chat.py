
import re

from database import connect, run_query
from llm import ask_model


MISSING = [
    "profit", "stock", "inventory", "phone",
    "email", "address", "rating", "discount"
]

WRITE = r"^\s*(please\s+)?(delete|drop|update|insert|remove|alter|change)\b"


def guard(question):
    """Fixed checks in Python, before calling the AI model."""

    q = question.lower()

    # 1. Block requests to modify database records
    if re.search(WRITE, q):
        return "I can only read the data. I cannot change or delete it."

    # 2. Check for information unavailable in the database
    for word in MISSING:
        if re.search(rf"\b{word}\b", q):
            return f"The shop database has no {word} information."

    # 3. Check duplicate customer names
    conn = connect()

    try:
        shared = conn.execute(
            "SELECT name, GROUP_CONCAT(city) "
            "FROM customers "
            "GROUP BY name "
            "HAVING COUNT(*) > 1"
        ).fetchall()
    finally:
        conn.close()

    for name, cities in shared:
        cities = cities.split(",")

        if (
            re.search(rf"\b{re.escape(name.lower())}\b", q)
            and not any(city.lower() in q for city in cities)
        ):
            return (
                f"There is more than one {name}. "
                f"Which one: {' or '.join(cities)}?"
            )

    return None


def describe(columns, rows):
    """Create an English answer using actual database results."""

    if not rows or all(v is None for v in rows[0]):
        return "I found no matching records."

    if len(rows) == 1:
        parts = []

        for column, value in zip(columns, rows[0]):
            label = (
                "Answer"
                if "(" in column
                else column.replace("_", " ").capitalize()
            )

            parts.append(f"{label}: {value}")

        return ", ".join(parts)

    return f"I found {len(rows)} results. See the table below."


def answer(question, history, model=ask_model):

    # 1. Run fixed safety checks
    message = guard(question)

    if message:
        history.append((
            question,
            {"action": "clarify", "sql": "", "message": message}
        ))

        return {"text": message}

    error = None

    # 2. Try the AI-generated SQL, with one retry if needed
    for _ in range(2):

        try:
            reply = model(question, history, error)

        except OSError:
            return {
                "text": "Cannot reach Ollama. Please check that it is running."
            }

        except ValueError:
            error = "the reply was not valid JSON"
            continue

        # 3. Handle clarify and unavailable responses
        if reply.get("action") != "sql":
            history.append((question, reply))

            return {
                "text": reply.get("message") or "Could you rephrase that?"
            }

        # 4. Execute SQL using the database safety layer
        try:
            columns, rows = run_query(reply.get("sql", ""))

        except Exception as exc:
            error = str(exc)
            continue

        # 5. Save conversation history
        history.append((question, reply))

        # 6. Return actual database results
        return {
            "text": describe(columns, rows),
            "sql": reply["sql"],
            "columns": columns,
            "rows": rows
        }

    return {
        "text": "I could not answer that reliably. Please rephrase the question."
    }
