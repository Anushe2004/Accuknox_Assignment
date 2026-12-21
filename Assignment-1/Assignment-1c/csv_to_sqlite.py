import csv
import sqlite3

try:

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            age INTEGER,
            city TEXT
        )
    """)

    cursor.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email ON users (email)")

    inserted_entries = 0
    skipped_entries = 0

    with open("users.csv", mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute("INSERT OR IGNORE INTO users (name, email, age, city) VALUES (?, ?, ?, ?)",
                       (row["name"], 
                        row["email"], 
                        int(row["age"]), 
                        row["city"]))

            if cursor.rowcount == 1:
                inserted_entries += 1
            else:
                skipped_entries += 1

    conn.commit()
    print("New records added : ", inserted_entries)
    print("Duplicate records avoided :", skipped_entries)

except FileNotFoundError:
    conn.rollback()
    print("Error users.csv file not found")

except (ValueError, KeyError) as e:
    conn.rollback()
    print("Invalid csv data : ", e)

except sqlite3.Error as e:
    conn.rollback()
    print("Database error :", e)

finally:
    if conn is not None:
        conn.close()



