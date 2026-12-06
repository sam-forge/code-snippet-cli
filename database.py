
import sqlite3

def connect_db():
    # Step 1: Connect to SQLite database
    conn = sqlite3.connect("snippets.db")

    # Step 2: Create cursor
    cursor = conn.cursor()

    # Step 3: Create snippets table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS snippets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            code TEXT NOT NULL,
            language TEXT NOT NULL,
            tags TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Step 4: Save changes
    conn.commit()

    # Verify table exists
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table' AND name='snippets';
    """)

    result = cursor.fetchall()
    print("Table verification:", result)

    # Step 5: Close connection
    conn.close()


if __name__ == "__main__":
    connect_db()
    print("Database connected and table created successfully!")
     
