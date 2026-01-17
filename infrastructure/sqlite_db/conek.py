import sqlite3

def get_db_connection():
    conn = sqlite3.connect("khs1.db")
    conn.row_factory = sqlite3.Row
    return conn
