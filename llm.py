import json
import urllib.request
from datetime import date

from database import get_schema

URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5-coder:3b"

RULES = """You turn a shop owner's question into one SQLite query.

Reply with JSON only:
{{"action": "...", "sql": "...", "message": "..."}}

action = "sql" (put the query in sql),
"clarify" (the question is vague; ask in message),
or "unavailable" (the data is not in the schema).

Schema:
{schema}

Rules:
- Give every calculated column a clear name with AS.
- Today is {today}. Dates are text in YYYY-MM-DD format.
- Order status is 'delivered', 'shipped' or 'cancelled'.
- Revenue or sales = SUM(order_items.quantity * order_items.unit_price)
  for delivered orders only.
  Revenue is always available: JOIN order_items with orders on order_id.
- "How many orders" counts all statuses unless the user names one.
- Count orders from the orders table. For orders from a city, JOIN orders
  with customers. Never count customers when the question asks for orders.
- "Orders by status" or "orders by city" means a count for each group,
  so use COUNT(*) with GROUP BY. Do not list every order.
- A follow-up such as "and for Coimbatore?" keeps the previous question
  and changes only the part mentioned.

Examples:

Q: How many customers are from Salem?
{{"action": "sql", "sql": "SELECT COUNT(*) AS customers FROM customers WHERE city = 'Salem'", "message": ""}}

Q: How many orders came from Salem?
{{"action": "sql", "sql": "SELECT COUNT(*) AS total_orders FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE c.city = 'Salem'", "message": ""}}

Q: What are the total sales?
{{"action": "sql", "sql": "SELECT SUM(oi.quantity * oi.unit_price) AS total_revenue FROM order_items oi JOIN orders o ON o.order_id = oi.order_id WHERE o.status = 'delivered'", "message": ""}}

Q: Show orders by status
{{"action": "sql", "sql": "SELECT status, COUNT(*) AS total_orders FROM orders GROUP BY status", "message": ""}}

Q: Show me the best ones
{{"action": "clarify", "sql": "", "message": "Best customers or best products, and by revenue or quantity?"}}
"""


def ask_model(question, history, error=None):

    # 1. Prepare system instructions with actual schema and date
    system = RULES.format(
        schema=get_schema(),
        today=date.today()
    )

    messages = [
        {"role": "system", "content": system}
    ]

    # 2. Add the previous 4 conversation turns
    for old_question, old_reply in history[-4:]:
        messages.append({
            "role": "user",
            "content": old_question
        })

        messages.append({
            "role": "assistant",
            "content": json.dumps(old_reply)
        })

    # 3. Add error information if the previous SQL failed
    if error:
        question += f"\nYour last query failed with: {error}. Fix it."

    # 4. Add the current question
    messages.append({
        "role": "user",
        "content": question
    })

    # 5. Prepare the request for Ollama
    body = json.dumps({
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0
        }
    }).encode("utf-8")

    request = urllib.request.Request(
        URL,
        body,
        {"Content-Type": "application/json"}
    )

    # 6. Send request and receive AI response
    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.load(response)

    # 7. Convert AI JSON text into a Python dictionary
    return json.loads(result["message"]["content"])