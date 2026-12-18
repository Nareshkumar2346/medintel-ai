import os
import psycopg2

conn = psycopg2.connect(dbname='medintel_db', user='postgres', password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''), host='localhost', port='5432')
cur = conn.cursor()

queries = [
    ("1. Drug Name Search", "EXPLAIN ANALYZE SELECT * FROM drugs WHERE lower(drug_name) LIKE 'warfa%';"),
    ("2. Interaction Lookup", "EXPLAIN ANALYZE SELECT * FROM drug_interactions WHERE drug_1_normalized = 'glyburide' AND drug_2_normalized = 'topamax';"),
    ("3. Reverse Interaction Lookup", "EXPLAIN ANALYZE SELECT * FROM drug_interactions WHERE drug_1_normalized = 'topamax' AND drug_2_normalized = 'glyburide';"),
    ("4. Cabinet Medications", "EXPLAIN ANALYZE SELECT * FROM user_medications WHERE user_id = 1 AND status = 'ACTIVE';"),
    ("5. Interaction History", "EXPLAIN ANALYZE SELECT * FROM interaction_checks WHERE user_id = 1 ORDER BY checked_at DESC;"),
    ("6. AI Evidence Retrieval", "EXPLAIN ANALYZE SELECT * FROM ai_message_evidence WHERE message_id = 1;")
]

print("=" * 70)
print("MEDINTEL AI — PHASE 27 QUERY PERFORMANCE EXPLAIN ANALYZE REPORT")
print("=" * 70)

for title, q in queries:
    print(f"\n--- {title} ---")
    cur.execute(q)
    rows = cur.fetchall()
    for r in rows:
        print(r[0])
