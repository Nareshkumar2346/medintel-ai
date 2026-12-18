import os
import psycopg2

try:
    conn = psycopg2.connect(
        dbname="medintel_db",
        user="postgres",
        password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''),
        host="localhost",
        port=5432
    )
    cur = conn.cursor()
    cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name")
    tables = [r[0] for r in cur.fetchall()]
    print(f"Total Public Tables: {len(tables)}")
    total_records = 0
    for t in tables:
        cur.execute(f'SELECT count(*) FROM "{t}"')
        cnt = cur.fetchone()[0]
        total_records += cnt
        print(f"  {t}: {cnt}")
    print(f"Total Database Records: {total_records}")
    conn.close()
except Exception as e:
    print("Database connection error:", e)
