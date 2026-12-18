import os
import psycopg2

conn = psycopg2.connect(dbname='medintel_db', user='postgres', password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''), host='localhost', port='5432')
cur = conn.cursor()

cur.execute("SELECT column_name FROM information_schema.columns WHERE table_name = 'drug_contraindications';")
print("drug_contraindications columns:", [r[0] for r in cur.fetchall()])

cur.execute("SELECT column_name FROM information_schema.columns WHERE table_name = 'drug_warnings';")
print("drug_warnings columns:", [r[0] for r in cur.fetchall()])

cur.close()
conn.close()
