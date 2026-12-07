import sqlite3

conn = sqlite3.connect("snippets.db")
cursor = conn.cursor()


def connect_db():
    # Step 1: Create snippets table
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

    # Step 2: Save changes
    conn.commit()

    # Step 3: Verify table exists
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table' AND name='snippets';
    """)

    result = cursor.fetchall()
    print("Table verification:", result)
    
# Function to add a new snippet
def add_snippet(title,code,language,tags):
    cursor.execute("""
        INSERT INTO snippets (title, code, language, tags) VALUES (?,?,?,?)
        """, (title, code, language, tags))

    conn.commit()
    
# Function to retrieve all snippets
def get_all_snippets():
    cursor.execute("SELECT * from snippets")
    result = cursor.fetchall()
    
    print("All snippets:", result)

# Function to retrieve a snippet by ID
def get_snippet_by_id(snippet_id):
    cursor.execute("SELECT * FROM snippets WHERE id=?", (snippet_id,))
    result = cursor.fetchall()
    if result:
        print(f"Snippet with ID {snippet_id}:", result)
    else:
        print(f"No snippet found with ID {snippet_id}")

# Function to search snippets by keyword in title, code, language, or tags
def search_snippets(keyword):
    cursor.execute("""
        SELECT * FROM snippets 
        WHERE title LIKE ? OR code LIKE ? OR language LIKE ? OR tags LIKE ?
        """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
        )
    result = cursor.fetchall()
    if result:
        print(f"Search result for '{keyword}':", result)
    else:
        print(f"No snippets found for keyword '{keyword}'")

# Function to update a snippet by ID
def update_snippet(snippet_id, title, code, language, tags):
    cursor.execute("""
        UPDATE snippets
        SET title = ?, code = ?, language = ?, tags = ?
        WHERE id = ?
        """, (title, code, language, tags, snippet_id))

    if cursor.rowcount > 0:
        print(f"Snippet with ID {snippet_id} updated successfully!")
    else:
        print(f"No snippet found with ID {snippet_id}")

    conn.commit()

# Function to delete a snippet by ID
def delete_snippet(snippet_id):
    cursor.execute("DELETE FROM snippets WHERE id = ?", (snippet_id,))

    if cursor.rowcount > 0:
        print(f"Snippet with ID {snippet_id} deleted successfully!")
    else:
        print(f"No snippet found with ID {snippet_id}")

    conn.commit()
    
def clear_database():
    cursor.execute("DELETE FROM snippets")

    cursor.execute("""
        DELETE FROM sqlite_sequence
        WHERE name = 'snippets'
    """)

    conn.commit()

    print("All records deleted. ID counter reset to 1!")


if __name__ == "__main__":

    # Step 1: Connect to database and create table
    connect_db()

    # Step 2: Clear old records and reset ID
    clear_database()

    # Step 3: Insert three new snippets
    add_snippet(
        "Hello World",
        "print('Hello, World!')",
        "Python",
        "basic,output"
    )

    add_snippet(
        "Addition Program",
        "a = 10\nb = 20\nprint(a + b)",
        "Python",
        "math,addition"
    )

    add_snippet(
        "Student Table",
        "CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER);",
        "SQL",
        "database,table"
    )

    # Step 4: Display all snippets
    print("\n--- ALL SNIPPETS ---")
    get_all_snippets()

    # Step 5: Retrieve snippet using ID
    print("\n--- GET SNIPPET BY ID ---")
    get_snippet_by_id(2)

    # Step 6: Search snippets
    print("\n--- SEARCH SNIPPETS ---")
    search_snippets("Python")

    # Step 7: Update snippet
    print("\n--- UPDATE SNIPPET ---")
    update_snippet(
        1,
        "Updated Hello World",
        "print('Hello from SQLite!')",
        "Python",
        "basic,updated"
    )

    # Step 8: Display updated records
    print("\n--- AFTER UPDATE ---")
    get_all_snippets()

    # Step 9: Delete a snippet
    print("\n--- DELETE SNIPPET ---")
    delete_snippet(3)

    # Step 10: Display remaining records
    print("\n--- AFTER DELETE ---")
    get_all_snippets()

    # Step 11: Close database connection
    conn.close()

    print("\nDatabase operations completed successfully!")
   
