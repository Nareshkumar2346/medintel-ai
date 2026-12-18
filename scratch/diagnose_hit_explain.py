import os
import psycopg2
import time

conn = psycopg2.connect(host="localhost", port=5432, dbname="medintel_db", user="postgres", password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''))
cur = conn.cursor()

# Find a real interaction pair matching Warfarin
cur.execute("SELECT id, drug1, drug2, severity, mechanism, source FROM drug_interactions WHERE LOWER(drug1)='warfarin' OR LOWER(drug2)='warfarin' LIMIT 5;")
print("=== Sample Warfarin rows in drug_interactions ===")
for r in cur.fetchall():
    print(" ", r)

# Check Glyburide + Topamax EXPLAIN ANALYZE
sql_hit = "EXPLAIN (ANALYZE, BUFFERS) SELECT * FROM drug_interactions WHERE (LOWER(drug1) = LOWER('Glyburide') AND LOWER(drug2) = LOWER('Topamax')) OR (LOWER(drug1) = LOWER('Topamax') AND LOWER(drug2) = LOWER('Glyburide')) ORDER BY id DESC;"
print("\n=== Positive Hit EXPLAIN ANALYZE (Glyburide + Topamax) ===")
cur.execute(sql_hit)
for r in cur.fetchall():
    print(" ", r[0])

# Measure 20 runs on hit pair
t0 = time.perf_counter()
for _ in range(20):
    cur.execute("SELECT * FROM drug_interactions WHERE (LOWER(drug1) = LOWER('Glyburide') AND LOWER(drug2) = LOWER('Topamax')) OR (LOWER(drug1) = LOWER('Topamax') AND LOWER(drug2) = LOWER('Glyburide')) ORDER BY id DESC;")
    rows = cur.fetchall()
avg_ms = (time.perf_counter() - t0) * 1000 / 20
print(f"Positive hit average latency (20 runs, rows={len(rows)}): {avg_ms:.2f} ms")

cur.close()
conn.close()
