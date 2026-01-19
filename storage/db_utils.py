import sqlite3

DB = "storage/database.db"

def save(df, table):
    conn = sqlite3.connect(DB)
    df.to_sql(table, conn, if_exists="append", index=False)
    conn.close()

def load(table):
    conn = sqlite3.connect(DB)
    df = conn.execute(f"SELECT * FROM {table}")
    rows = df.fetchall()
    conn.close()
    return rows
