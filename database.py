
import sqlite3

DB_PATH = r"C:\Users\Prajwal B B\OneDrive\Desktop\Neostats Hackathon AI Usecase 6\Neostats Hackathon AI Usecase\ridewise.db"

def connect_db():
    return sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True
    )


def run_query(query):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(query)
    results = cursor.fetchall()

    conn.close()

    return results

def inspect_database():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    tables = cursor.fetchall()

    print("\n===== RIDEWISE DATABASE =====")

    for table in tables:
        table_name = table[0]

        cursor.execute(f'SELECT COUNT(*) FROM "{table_name}"')
        count = cursor.fetchone()[0]

        print(f"{table_name}: {count} records")

    conn.close()

if __name__ == "__main__":
    inspect_database()
    print(run_query("SELECT full_name, kyc_status FROM customers LIMIT 5"))
    print(
    "Pending KYC customers:",
    run_query("""
        SELECT COUNT(*)
        FROM customers
        WHERE kyc_status = 'PENDING'
    """)
)


def get_table_schema():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    tables = cursor.fetchall()
    schema = ""

    for table in tables:
        table_name = table[0]

        cursor.execute(f'PRAGMA table_info("{table_name}")')
        columns = cursor.fetchall()

        schema += f"\nTable: {table_name}\n"

        for column in columns:
            schema += f"{column[1]} ({column[2]})\n"

    conn.close()
    return schema

print("\n===== DATABASE SCHEMA =====")
print(get_table_schema())