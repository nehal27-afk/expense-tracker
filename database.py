import sqlite3

def connect():
    return sqlite3.connect("data.db")

def create_table():
    con=connect()
    cur=con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS expense(
        id INTEGER PRIMARY KEY,
        amount REAL,
        category TEXT,
        date TEXT,
        note TEXT)
        """ )
    con.commit()
    con.close()
