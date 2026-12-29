import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "users.db"

if not DATABASE_PATH.exists():
    raise FileNotFoundError(
        f"Database not found: {DATABASE_PATH}"
    )


connection = sqlite3.connect(DATABASE_PATH)

try:
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """)

    tables = {row[0] for row in cursor.fetchall()}

    if "users" not in tables or "tasks" not in tables:
        raise RuntimeError(
            "Required users or tasks table not found"
        )

    cursor.execute("PRAGMA table_info(tasks)")
    columns = [column[1] for column in cursor.fetchall()]

    if "user_id" in columns:
        print("user_id column already exists")

    else:
        cursor.execute("""
            ALTER TABLE tasks
            ADD COLUMN user_id INTEGER
            REFERENCES users(id)
        """)

        connection.commit()

        print("user_id column added successfully")

finally:
    connection.close()