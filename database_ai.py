
from ai_engine import ask_ai
from database import run_query, get_table_schema


def generate_sql(question):

    schema = get_table_schema()

    prompt = f"""
You are a SQLite expert.

Convert the user's question into one SQLite SELECT query.

DATABASE SCHEMA:
{schema}

RULES:
1. Generate only SELECT queries.
2. Do not generate INSERT, UPDATE, DELETE, DROP or ALTER.
3. Use only tables and columns in the schema.
4. Return only SQL. No explanation or markdown.
5. Add LIMIT 100 when returning multiple records.
6. IMPORTANT: Database status values are stored in UPPERCASE.
7. Always use uppercase values for status comparisons.
   Example: 'PENDING', 'VERIFIED', 'REJECTED'.
8. Use the exact stored values for all database filters.

USER QUESTION:
{question}

SQL:
"""

    sql = ask_ai(prompt).strip()

    sql = sql.replace("```sql", "").replace("```", "").strip()

    return sql



def answer_database_question(question):

    sql = generate_sql(question)

    print("Generated SQL:", sql)

    normalized_sql = sql.upper().strip()

    if not normalized_sql.startswith("SELECT"):
        return "Sorry, I could not generate a safe database query."

    forbidden = [
        "INSERT", "UPDATE", "DELETE", "DROP",
        "ALTER", "CREATE", "ATTACH", "PRAGMA"
    ]

    for word in forbidden:
        if word in normalized_sql:
            return "The generated query was blocked for safety."

    try:
        results = run_query(sql)

        prompt = f"""
You are RideWise Mobility's database assistant.

Answer the customer's question using ONLY these database results.

Customer question:
{question}

SQL query:
{sql}

Database results:
{results}

Rules:
1. Give a clear, natural-language answer.
2. Do not invent information.
3. Do not change any numbers.
4. If there are no results, clearly say no matching records were found.
5. Keep the answer concise.

Answer:
"""

        return ask_ai(prompt)

    except Exception as e:
        return f"Database query error: {e}"



if __name__ == "__main__":

    question = input("Ask a RideWise database question: ")

    answer = answer_database_question(question)

    print("\nRideWise Database Answer:")
    print(answer)
