import os
import psycopg2
import time

conn = psycopg2.connect(host="localhost", port=5432, dbname="medintel_db", user="postgres", password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''))
cur = conn.cursor()

queries = [
    (
        "DrugInteractionRepository.findInteractionBidirectional (LOWER(drug1), LOWER(drug2))",
        "EXPLAIN (ANALYZE, BUFFERS) SELECT * FROM drug_interactions WHERE (LOWER(drug1) = LOWER('Warfarin') AND LOWER(drug2) = LOWER('Aspirin')) OR (LOWER(drug1) = LOWER('Aspirin') AND LOWER(drug2) = LOWER('Warfarin')) ORDER BY id DESC;"
    ),
    (
        "DrugRepository.findFirstByDrugNameIgnoreCaseOrNormalizedNameIgnoreCase",
        "EXPLAIN (ANALYZE, BUFFERS) SELECT * FROM drugs WHERE LOWER(drug_name) = LOWER('Warfarin') OR LOWER(normalized_name) = LOWER('warfarin') LIMIT 1;"
    ),
    (
        "DrugRepository.findByDrugNameContainingIgnoreCase",
        "EXPLAIN (ANALYZE, BUFFERS) SELECT * FROM drugs WHERE LOWER(drug_name) LIKE LOWER('%warfarin%');"
    ),
    (
        "DrugRepository.findAllDrugNames (Projection)",
        "EXPLAIN (ANALYZE, BUFFERS) SELECT id, drug_name, generic_name FROM drugs ORDER BY drug_name ASC;"
    ),
    (
        "UserMedicationRepository.findByUserEmailOrderByCreatedAtDesc",
        "EXPLAIN (ANALYZE, BUFFERS) SELECT * FROM user_medications WHERE user_email = 'patient@example.com' ORDER BY created_at DESC;"
    ),
]

for title, sql in queries:
    print(f"\n=== {title} ===")
    print(f"SQL: {sql}")
    cur.execute(sql)
    for row in cur.fetchall():
        print(" ", row[0])

# Measure 20-run average of actual JPA bidirectional query
t0 = time.perf_counter()
for _ in range(20):
    cur.execute("SELECT * FROM drug_interactions WHERE (LOWER(drug1) = LOWER('Warfarin') AND LOWER(drug2) = LOWER('Aspirin')) OR (LOWER(drug1) = LOWER('Aspirin') AND LOWER(drug2) = LOWER('Warfarin')) ORDER BY id DESC;")
    cur.fetchall()
avg_ms = (time.perf_counter() - t0) * 1000 / 20
print(f"\nAverage bidirectional SQL execution (20 runs): {avg_ms:.2f} ms")

cur.close()
conn.close()
