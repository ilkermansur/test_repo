import sqlite3
import datetime

DB_FILE = "log.db"

def create_table():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""

    CREATE TABLE IF NOT EXISTS history (
                id      INTEGER PRIMARY KEY, 
                time    TEXT NOT NULL, 
                process_type      TEXT NOT NULL, 
                pattern TEXT NOT NULL DEFAULT '' 
            )

    """)
    conn.commit()
    conn.close()

create_table()

def add_row(time:str, process_type:str, pattern:str = ""):

    conn = sqlite3.connect(DB_FILE)

    conn.execute("INSERT INTO history (time, process_type, pattern) VALUES (?,  ?, ?)", (time, process_type, pattern))

    conn.commit()
    conn.close()


def get_record() -> list:
    conn = sqlite3.connect(DB_FILE)
    row = conn.execute("SELECT * FROM history ORDER BY id").fetchall()
    conn.close()
    return row