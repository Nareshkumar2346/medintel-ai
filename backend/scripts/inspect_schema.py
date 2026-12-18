import os
import psycopg2

conn = psycopg2.connect(
    dbname="medintel_db",
    user="postgres",
    password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''),
    host="localhost",
    port=5432
)
cursor = conn.cursor()

for tbl in ["drugs", "drug_interactions", "user_medications"]:
    print(f"=== Table: {tbl} ===")
    cursor.execute(f"SELECT column_name, data_type, character_maximum_length, is_nullable FROM information_schema.columns WHERE table_name = '{tbl}' ORDER BY ordinal_position")
    cols = cursor.fetchall()
    for c in cols:
        print(f"  {c[0]}: {c[1]} (max_len={c[2]}, nullable={c[3]})")
    print()

conn.close()
