import os
import psycopg2

conn = psycopg2.connect(host="localhost", port=5432, dbname="medintel_db", user="postgres", password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''))
cur = conn.cursor()

cur.execute("""
    SELECT table_name, column_name, data_type, character_maximum_length, is_nullable
    FROM information_schema.columns
    WHERE table_schema = 'public'
    ORDER BY table_name, ordinal_position;
""")
rows = cur.fetchall()
curr_t = None
for t, c, dt, ml, nul in rows:
    if t != curr_t:
        print(f"\nTABLE: {t}")
        curr_t = t
    len_str = f"({ml})" if ml else ""
    print(f"  {c}: {dt}{len_str} nullable={nul}")

cur.execute("""
    SELECT tc.table_name, kcu.column_name, ccu.table_name AS ref_table, ccu.column_name AS ref_col, rc.delete_rule
    FROM information_schema.table_constraints tc
    JOIN information_schema.key_column_usage kcu ON tc.constraint_name = kcu.constraint_name
    JOIN information_schema.constraint_column_usage ccu ON ccu.constraint_name = tc.constraint_name
    JOIN information_schema.referential_constraints rc ON rc.constraint_name = tc.constraint_name
    WHERE tc.constraint_type = 'FOREIGN KEY'
    ORDER BY tc.table_name, kcu.column_name;
""")
print("\nFOREIGN KEYS:")
for r in cur.fetchall():
    print(f"  {r[0]}.{r[1]} -> {r[2]}.{r[3]} (ON DELETE {r[4]})")

cur.execute("""
    SELECT tc.table_name, kcu.column_name, tc.constraint_name
    FROM information_schema.table_constraints tc
    JOIN information_schema.key_column_usage kcu ON tc.constraint_name = kcu.constraint_name
    WHERE tc.constraint_type = 'UNIQUE' AND tc.table_schema = 'public'
    ORDER BY tc.table_name;
""")
print("\nUNIQUE CONSTRAINTS:")
for r in cur.fetchall():
    print(f"  {r[0]}.{r[1]} ({r[2]})")

cur.close()
conn.close()
