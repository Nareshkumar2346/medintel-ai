import os
import psycopg2
import json

conn = psycopg2.connect(dbname='medintel_db', user='postgres', password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''), host='localhost', port='5432')
cur = conn.cursor()

# Get all tables in public schema
cur.execute("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'public'
    ORDER BY table_name;
""")
tables = [r[0] for r in cur.fetchall()]

inventory = {}

for table in tables:
    cur.execute(f'SELECT COUNT(*) FROM "{table}";')
    row_count = cur.fetchone()[0]

    cur.execute(f"""
        SELECT column_name, data_type, is_nullable
        FROM information_schema.columns
        WHERE table_name = '{table}'
        ORDER BY ordinal_position;
    """)
    cols = cur.fetchall()

    cur.execute(f"""
        SELECT kcu.column_name
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu
          ON tc.constraint_name = kcu.constraint_name
         AND tc.table_schema = kcu.table_schema
        WHERE tc.constraint_type = 'PRIMARY KEY'
          AND tc.table_name = '{table}';
    """)
    pk = [r[0] for r in cur.fetchall()]

    cur.execute(f"""
        SELECT kcu.column_name, ccu.table_name AS foreign_table_name, ccu.column_name AS foreign_column_name
        FROM information_schema.table_constraints AS tc
        JOIN information_schema.key_column_usage AS kcu
          ON tc.constraint_name = kcu.constraint_name
         AND tc.table_schema = kcu.table_schema
        JOIN information_schema.constraint_column_usage AS ccu
          ON ccu.constraint_name = tc.constraint_name
         AND ccu.table_schema = tc.table_schema
        WHERE tc.constraint_type = 'FOREIGN KEY'
          AND tc.table_name = '{table}';
    """)
    fks = cur.fetchall()

    cur.execute(f"""
        SELECT indexname, indexdef
        FROM pg_indexes
        WHERE tablename = '{table}';
    """)
    indexes = cur.fetchall()

    inventory[table] = {
        'row_count': row_count,
        'columns': [{"name": c[0], "type": c[1], "nullable": c[2]} for c in cols],
        'pk': pk,
        'fks': [{"column": f[0], "foreign_table": f[1], "foreign_column": f[2]} for f in fks],
        'indexes': [{"name": i[0], "def": i[1]} for i in indexes]
    }

print(json.dumps(inventory, indent=2))
