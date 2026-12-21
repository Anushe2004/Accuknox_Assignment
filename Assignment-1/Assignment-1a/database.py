import sqlite3

def create_connection(db_file):
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(f"Connected to database: {db_file}")
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")

    return conn

def create_books_table(conn):
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        cursor.execute(
"""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                author_name TEXT,
                first_publish_year INTEGER,
                book_key TEXT UNIQUE
            )
        """
        )
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"Error creating books table : {e}")
        return False


def insert_books_table(conn, books):
    if not books or conn is None:
        return False
    try:
        cursor = conn.cursor()
        records = []
        for book in books:
            authors = book.get('author_name', [])
            records.append(
                (
                    book.get('title'),
                    ', '.join(authors) if authors else None,
                    book.get('first_publish_year'),
                    book.get('key')
                )
            )
        cursor.executemany(
            """
            INSERT OR IGNORE INTO books
            (title, author_name, first_publish_year, book_key)
            VALUES (?, ?, ?, ?)
            """,
            records
        )
        conn.commit()
        return True
    except sqlite3.Error as e:
        conn.rollback()
        print(f"Error while inserting data : {e}")
        return False

def fetch_books(conn):
    if conn is None:
        return []
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, title, author_name, first_publish_year, book_key
            FROM books
        """)
        return cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Error retrieving books {e}")
        return 



    


