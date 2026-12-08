import sqlite3

class Database:
    
    def __init__(self, db_path="snippets.db"):
        self.db_path = db_path
    
    def _get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def connect_db(self):
        
        #initialize the connection and cursor
        self.conn = self._get_connection()
        self.cursor =  self.conn.cursor()
        
        # Step 1: Create snippets table
        self.cursor.execute("""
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
        self.conn.commit()

        # Step 3: Verify table exists
        self.cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type='table' AND name='snippets';
        """)

        result = self.cursor.fetchall()
        print("Table verification:", result)
    
    # Function to add a new snippet
    def add_snippet(self, title, code, language, tags):
        self.cursor.execute("""
            INSERT INTO snippets (title, code, language, tags) VALUES (?,?,?,?)
            """, (title, code, language, tags))

        self.conn.commit()
    
    # Function to retrieve all snippets
    def get_all_snippets(self):
        self.cursor.execute("SELECT * from snippets")
        return self.cursor.fetchall()

    # Function to retrieve a snippet by ID
    def get_snippet_by_id(self, snippet_id):
        self.cursor.execute("SELECT * FROM snippets WHERE id=?", (snippet_id,))
        return self.cursor.fetchone()

    # Function to search snippets by keyword in title, code, language, or tags
    def search_snippets(self, keyword):
        self.cursor.execute("""
            SELECT * FROM snippets 
            WHERE title LIKE ? OR code LIKE ? OR language LIKE ? OR tags LIKE ?
            """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
        )
        return self.cursor.fetchall()

    # Function to update a snippet by ID
    def update_snippet(self, snippet_id, title, code, language, tags):
        self.cursor.execute("""
            UPDATE snippets
            SET title = ?, code = ?, language = ?, tags = ?
            WHERE id = ?
        """, (title, code, language, tags, snippet_id))

        self.conn.commit()
        return self.cursor.rowcount

    # Function to delete a snippet by ID
    def delete_snippet(self, snippet_id):
        self.cursor.execute("DELETE FROM snippets WHERE id = ?", (snippet_id,))
        self.conn.commit()
        return self.cursor.rowcount

    # Function to clear the database and reset the ID counter
    def clear_database(self):
        self.cursor.execute("DELETE FROM snippets")

        self.cursor.execute("""
            DELETE FROM sqlite_sequence
            WHERE name = 'snippets'
        """)
        self.conn.commit()


if __name__ == "__main__":

    db = Database()

    # 1. Connect to database and create table
    db.connect_db()

    # 2. Insert snippets
    db.add_snippet(
        "Addition",
        "a = 10\nb = 20\nprint(a + b)",
        "Python",
        "math,addition"
    )

    db.add_snippet(
        "Multiplication",
        "a = 5\nb = 4\nprint(a * b)",
        "Python",
        "math,multiplication"
    )

    # 3. Retrieve all snippets
    print("\nAll Snippets:")
    print(db.get_all_snippets())

    # 4. Retrieve snippet by ID
    print("\nSnippet with ID 1:")
    print(db.get_snippet_by_id(1))

    # 5. Search snippets
    print("\nSearch Results:")
    print(db.search_snippets("Python"))

    # 6. Update snippet
    print("\nUpdating snippet:")
    print(db.update_snippet(
        1,
        "Updated Addition",
        "a = 100\nb = 200\nprint(a + b)",
        "Python",
        "math,addition,updated"
    ))

    # 7. Delete snippet
    print("\nDeleting snippet:")
    print(db.delete_snippet(2))

    # 8. Display final records
    print("\nFinal Database Records:")
    print(db.get_all_snippets())

    # 9. Close database connection
    db.conn.close()