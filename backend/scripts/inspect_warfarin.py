import os
import psycopg2
import json

conn = psycopg2.connect(dbname="medintel_db", user="postgres", password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''), host="localhost", port=5432)
cursor = conn.cursor()

print("=== 1. INSPECTING DRUGS TABLE FOR WARFARIN ENTRIES ===")
cursor.execute("""
    SELECT id, drug_name, generic_name, category, dosage, description, manufacturer, precautions, side_effects, normalized_name, pubchem_cid, atc_codes, created_at
    FROM drugs
    WHERE LOWER(drug_name) LIKE '%warfarin%' OR LOWER(normalized_name) LIKE '%warfarin%'
""")
cols = [desc[0] for desc in cursor.description]
rows = cursor.fetchall()

warfarin_drugs = []
for r in rows:
    d = dict(zip(cols, [str(val) if val is not None else None for val in r]))
    warfarin_drugs.append(d)
    print(json.dumps(d, indent=2))

print("\n=== 2. INSPECTING DRUG_INTERACTIONS TABLE FOR WARFARIN ENTRIES ===")
cursor.execute("""
    SELECT id, drug1, drug2, interaction, recommendation, severity, source, drug_1_normalized, drug_2_normalized, drug_pair_key, created_at
    FROM drug_interactions
    WHERE LOWER(drug1) LIKE '%warfarin%' OR LOWER(drug2) LIKE '%warfarin%'
       OR LOWER(drug_1_normalized) LIKE '%warfarin%' OR LOWER(drug_2_normalized) LIKE '%warfarin%'
    LIMIT 20
""")
cols_di = [desc[0] for desc in cursor.description]
rows_di = cursor.fetchall()
print(f"Total matching DDI rows found (sample up to 20): {len(rows_di)}")
for r in rows_di:
    d = dict(zip(cols_di, [str(val) if val is not None else None for val in r]))
    print(f"  ID {d['id']}: '{d['drug1']}' ({d['drug_1_normalized']}) + '{d['drug2']}' ({d['drug_2_normalized']}) -> Severity: {d['severity']}, Text: {d['interaction']}")

print("\n=== 3. SEARCHING SPECIFIC PAIR: (R)-warfarin AND (S)-Warfarin ===")
cursor.execute("""
    SELECT id, drug1, drug2, interaction, severity, drug_pair_key
    FROM drug_interactions
    WHERE (LOWER(drug1) LIKE '%(r)-warfarin%' AND LOWER(drug2) LIKE '%(s)-warfarin%')
       OR (LOWER(drug1) LIKE '%(s)-warfarin%' AND LOWER(drug2) LIKE '%(r)-warfarin%')
       OR (drug_1_normalized = '(r)-warfarin' AND drug_2_normalized = '(s)-warfarin')
       OR (drug_1_normalized = '(s)-warfarin' AND drug_2_normalized = '(r)-warfarin')
""")
pair_res = cursor.fetchall()
print(f"Exact pair DDI records count: {len(pair_res)}")

conn.close()
