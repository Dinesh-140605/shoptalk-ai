from database import run_query

query = "SELECT load_extension('test')"

try:
    print(run_query(query))
except Exception as e:
    print("Blocked:", type(e).__name__, e)