import sqlite3
import datetime

DB_FILE = "inventory.db"

def create_table():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""

    CREATE TABLE IF NOT EXISTS device (
                id      INTEGER PRIMARY KEY, 
                name    TEXT NOT NULL UNIQUE, 
                ip      TEXT NOT NULL, 
                location TEXT NOT NULL DEFAULT '' 
            )

    """)
    conn.commit()
    conn.close()

create_table()

def add_row(name:str, ip:str, location:str = ""):

    conn = sqlite3.connect(DB_FILE)

    conn.execute("INSERT INTO device (name, ip, location) VALUES (?,  ?, ?)", (name, ip, location))

    conn.commit()
    conn.close()


def get_record() -> list:
    conn = sqlite3.connect(DB_FILE)
    row = conn.execute("SELECT * FROM device ORDER BY name").fetchall()
    conn.close()
    return row


simdi = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print (simdi)