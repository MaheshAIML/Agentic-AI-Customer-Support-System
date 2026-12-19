import sqlite3

DB_NAME = "support.db"

def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            issue TEXT,
            status TEXT DEFAULT 'Open'
        )
    """)
    conn.commit()
    conn.close()

def create_ticket(customer_name: str, issue: str) -> str:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tickets (customer_name, issue) VALUES (?, ?)",
        (customer_name, issue)
    )
    ticket_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return f"Ticket #{ticket_id} created for {customer_name}: {issue}"

