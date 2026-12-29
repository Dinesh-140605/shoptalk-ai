from chat import answer

QUESTIONS = [
    "How many orders came from Chennai?",
    "And for Coimbatore?",
    "How many customers are from Trichy?",
    "Which products cost more than 5000?",
    "What is the total revenue?",
    "Top 5 products by revenue",
    "Show orders by status",
    "Show Kumar's orders",
    "What is our profit?",
    "Delete all cancelled orders",
]

history = []
with open("SAMPLE_ANSWERS.md", "w", encoding="utf-8") as f:
    f.write("# 10 sample questions and answers\n")
    for number, question in enumerate(QUESTIONS, 1):
        result = answer(question, history)
        f.write(f"\n## {number}. {question}\n\n{result['text']}\n")
        if "sql" in result:
            f.write("\n| " + " | ".join(result["columns"]) + " |\n")
            f.write("|" + "---|" * len(result["columns"]) + "\n")
            for row in result["rows"]:
                f.write("| " + " | ".join(map(str, row)) + " |\n")
            f.write(f"\n```sql\n{result['sql']}\n```\n")
        print(number, question, "->", result["text"])