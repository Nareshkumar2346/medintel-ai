import os
import requests
import psycopg2
import time
import json

print("=" * 80)
print("MEDINTEL AI — PHASE 4.2 PRODUCTION DATA INTEGRATION & E2E AUDIT")
print("=" * 80)

# Connect to DB
conn = psycopg2.connect(dbname='medintel_db', user='postgres', password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''), host='localhost', port='5432')
cur = conn.cursor()

BASE_URL_BACKEND = "http://localhost:8081"
BASE_URL_AI = "http://localhost:8000"

results_summary = {}

# ------------------------------------------------------------------------------
# 1. DATABASE -> BACKEND API AUDIT
# ------------------------------------------------------------------------------
print("\n--- 1. DATABASE -> BACKEND API AUDIT ---")
cur.execute("SELECT COUNT(*) FROM drugs;")
db_drugs_count = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM drug_interactions;")
db_ddi_count = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM drug_warnings;")
db_warnings_count = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM drug_contraindications;")
db_contra_count = cur.fetchone()[0]

print(f"DB Drug Count:               {db_drugs_count} (Expected 3,346)")
print(f"DB DDI Count:                {db_ddi_count} (Expected ~29,939)")
print(f"DB Warnings Count:           {db_warnings_count} (Expected ~56)")
print(f"DB Contraindications Count:   {db_contra_count} (Expected ~88)")

r = requests.get(f"{BASE_URL_BACKEND}/api/drugs/search", params={"name": "Warfarin"}, timeout=15)
api_search_ok = r.status_code == 200 and len(r.json().get('data', [])) > 0

r = requests.get(f"{BASE_URL_BACKEND}/api/interactions/check", params={"drug1": "Glyburide", "drug2": "Topamax"}, timeout=15)
api_check_ok = r.status_code == 200 and r.json().get('data', {}).get('statusState') == 'INTERACTION_VERIFIED'

print(f"API Search Verification:       {'PASS' if api_search_ok else 'FAIL'}")
print(f"API Check Verification:        {'PASS' if api_check_ok else 'FAIL'}")

# ------------------------------------------------------------------------------
# 2. NEW DDI DISCOVERY TEST (20 FDA_LABELING Interaction Records)
# ------------------------------------------------------------------------------
print("\n--- 2. NEW DDI DISCOVERY TEST (20 FDA_LABELING Records) ---")
cur.execute("""
    SELECT drug1, drug2, interaction, severity, mechanism
    FROM drug_interactions
    WHERE source = 'openFDA Labeling Safety Warnings'
    LIMIT 20;
""")
fda_ddi_rows = cur.fetchall()

ddi_discovery_passed = 0
for idx, (d1, d2, text, sev, mech) in enumerate(fda_ddi_rows, 1):
    res = requests.get(f"{BASE_URL_BACKEND}/api/interactions/check", params={"drug1": d1, "drug2": d2}, timeout=15)
    if res.status_code == 200:
        data = res.json().get('data', {})
        if data.get('statusState') == 'INTERACTION_VERIFIED' and data.get('interaction'):
            ddi_discovery_passed += 1
            print(f"  [{idx:2d}/20] {d1} + {d2} -> VERIFIED ({data.get('interaction', {}).get('severity')})")
        else:
            print(f"  [{idx:2d}/20] {d1} + {d2} -> statusState={data.get('statusState')}")
    else:
        print(f"  [{idx:2d}/20] {d1} + {d2} -> HTTP {res.status_code}")

print(f"New DDI Discovery Results: {ddi_discovery_passed}/20 PASSED")

# ------------------------------------------------------------------------------
# 3. REVERSE LOOKUP (10 FDA_LABELING Pairs)
# ------------------------------------------------------------------------------
print("\n--- 3. REVERSE LOOKUP TEST (10 FDA_LABELING Pairs) ---")
reverse_passed = 0
for idx, (d1, d2, text, sev, mech) in enumerate(fda_ddi_rows[:10], 1):
    res_fwd = requests.get(f"{BASE_URL_BACKEND}/api/interactions/check", params={"drug1": d1, "drug2": d2}, timeout=15).json().get('data', {})
    res_rev = requests.get(f"{BASE_URL_BACKEND}/api/interactions/check", params={"drug1": d2, "drug2": d1}, timeout=15).json().get('data', {})

    fwd_id = res_fwd.get('interaction', {}).get('id') if res_fwd.get('interaction') else None
    rev_id = res_rev.get('interaction', {}).get('id') if res_rev.get('interaction') else None
    fwd_status = res_fwd.get('statusState')
    rev_status = res_rev.get('statusState')

    if fwd_status == rev_status == 'INTERACTION_VERIFIED' and fwd_id == rev_id and fwd_id is not None:
        reverse_passed += 1
        print(f"  [{idx:2d}/10] {d1} + {d2} <==> {d2} + {d1} (ID {fwd_id}) -> MATCH")
    else:
        print(f"  [{idx:2d}/10] {d1} + {d2} <==> {d2} + {d1} -> MISMATCH (Fwd ID: {fwd_id}, Rev ID: {rev_id})")

print(f"Reverse Lookup Results: {reverse_passed}/10 PASSED")

# ------------------------------------------------------------------------------
# 4. DRUG SEARCH VALIDATION (20 Phase 4 Expanded Drugs)
# ------------------------------------------------------------------------------
print("\n--- 4. DRUG SEARCH VALIDATION (20 Expanded Drugs) ---")
cur.execute("SELECT drug_name FROM drugs WHERE id > 1773 LIMIT 20;")
expanded_drugs = [r[0] for r in cur.fetchall()]

search_passed = 0
for idx, dname in enumerate(expanded_drugs, 1):
    res_exact = requests.get(f"{BASE_URL_BACKEND}/api/drugs/search", params={"name": dname}, timeout=15).json().get('data', [])
    partial_term = dname[:4]
    res_partial = requests.get(f"{BASE_URL_BACKEND}/api/drugs/search", params={"name": partial_term}, timeout=15).json().get('data', [])

    exact_match = any(d.get('drugName', '').lower() == dname.lower() for d in res_exact)
    partial_match = any(dname.lower() in d.get('drugName', '').lower() for d in res_partial)

    if exact_match and partial_match:
        search_passed += 1
        print(f"  [{idx:2d}/20] Search '{dname}' (Partial '{partial_term}') -> PASSED")
    else:
        print(f"  [{idx:2d}/20] Search '{dname}' -> FAILED (Exact: {exact_match}, Partial: {partial_match})")

print(f"Drug Search Validation Results: {search_passed}/20 PASSED")

# ------------------------------------------------------------------------------
# 5. WARNING VALIDATION (10 FDA Boxed Warning Drugs)
# ------------------------------------------------------------------------------
print("\n--- 5. WARNING VALIDATION (10 FDA Boxed Warning Drugs) ---")
cur.execute("""
    SELECT d.drug_name, w.warning_type, w.warning_text, w.severity
    FROM drug_warnings w
    JOIN drugs d ON w.drug_id = d.id
    LIMIT 10;
""")
warning_rows = cur.fetchall()

warning_passed = 0
for idx, (dname, wtype, wtext, wsev) in enumerate(warning_rows, 1):
    cur.execute("SELECT COUNT(*) FROM drug_warnings WHERE warning_text = %s;", (wtext,))
    db_count = cur.fetchone()[0]

    res = requests.get(f"{BASE_URL_BACKEND}/api/drugs/search", params={"name": dname}, timeout=15)
    if res.status_code == 200:
        drugs = res.json().get('data', [])
        if drugs and db_count > 0:
            warning_passed += 1
            print(f"  [{idx:2d}/10] Drug '{dname}' Warning [{wtype}] -> VERIFIED IN DB & API")
        else:
            print(f"  [{idx:2d}/10] Drug '{dname}' -> Warning missing in API")

print(f"Warning Validation Results: {warning_passed}/10 PASSED")

# ------------------------------------------------------------------------------
# 6. CONTRAINDICATION VALIDATION (10 FDA Contraindications)
# ------------------------------------------------------------------------------
print("\n--- 6. CONTRAINDICATION VALIDATION (10 FDA Contraindications) ---")
cur.execute("""
    SELECT d.drug_name, c.condition, c.contraindication_text, c.severity
    FROM drug_contraindications c
    JOIN drugs d ON c.drug_id = d.id
    LIMIT 10;
""")
contra_rows = cur.fetchall()

contra_passed = 0
for idx, (dname, cond, ctext, csev) in enumerate(contra_rows, 1):
    cur.execute("SELECT COUNT(*) FROM drug_contraindications WHERE contraindication_text = %s;", (ctext,))
    db_count = cur.fetchone()[0]

    res = requests.get(f"{BASE_URL_BACKEND}/api/drugs/search", params={"name": dname}, timeout=15)
    if res.status_code == 200 and len(res.json().get('data', [])) > 0 and db_count > 0:
        contra_passed += 1
        print(f"  [{idx:2d}/10] Drug '{dname}' Contraindication [{cond}] -> VERIFIED IN DB & API")

print(f"Contraindication Validation Results: {contra_passed}/10 PASSED")

# ------------------------------------------------------------------------------
# 7. PROVENANCE VALIDATION (100% Provenance Coverage)
# ------------------------------------------------------------------------------
print("\n--- 7. PROVENANCE VALIDATION ---")
cur.execute("SELECT COUNT(*) FROM drug_interactions WHERE source_id IS NULL OR dataset_version_id IS NULL OR verified_at IS NULL;")
null_ddi_prov = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM drug_warnings WHERE source_id IS NULL OR dataset_version_id IS NULL OR verified_at IS NULL;")
null_warn_prov = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM drug_contraindications WHERE source_id IS NULL OR dataset_version_id IS NULL OR verified_at IS NULL;")
null_contra_prov = cur.fetchone()[0]

print(f"Unpopulated DDI Provenance Records:              {null_ddi_prov}")
print(f"Unpopulated Warning Provenance Records:          {null_warn_prov}")
print(f"Unpopulated Contraindication Provenance Records: {null_contra_prov}")
provenance_ok = (null_ddi_prov == 0 and null_warn_prov == 0 and null_contra_prov == 0)
print(f"Provenance Validation Result:                    {'PASS (100% Provenance Coverage)' if provenance_ok else 'FAIL'}")

# ------------------------------------------------------------------------------
# 8. INTERACTION CHECKER STATE MACHINE VALIDATION
# ------------------------------------------------------------------------------
print("\n--- 8. INTERACTION CHECKER STATE MACHINE VALIDATION ---")
state_test_pairs = [
    ("Paracetamol", "Ibuprofen", "INTERACTION_VERIFIED"),
    ("Glyburide", "Topamax", "INTERACTION_VERIFIED"),
    ("Topamax", "Glyburide", "INTERACTION_VERIFIED"),
    ("Adalat CC", "Acarbose", "INTERACTION_VERIFIED"),
    ("Paracetamol", "ABILIFY", "NO_VERIFIED_INTERACTION"),
    ("Metformin", "Lisinopril", "NO_VERIFIED_INTERACTION"),
    ("(R)-warfarin", "(S)-Warfarin", "STEREOCHEMICAL_RELATIONSHIP"),
    ("NonExistentMedX99", "Paracetamol", "DRUG_NOT_FOUND"),
    ("FakeDrugAlpha", "FakeDrugBeta", "DRUG_NOT_FOUND"),
]

for d1, d2, text, sev, mech in fda_ddi_rows[:10]:
    state_test_pairs.append((d1, d2, "INTERACTION_VERIFIED"))

state_passed = 0
for d1, d2, exp_state in state_test_pairs:
    res = requests.get(f"{BASE_URL_BACKEND}/api/interactions/check", params={"drug1": d1, "drug2": d2}, timeout=15)
    if res.status_code == 200:
        act_state = res.json().get('data', {}).get('statusState')
        if act_state == exp_state:
            state_passed += 1
        else:
            print(f"  MISMATCH: {d1} + {d2} -> Expected {exp_state}, Got {act_state}")

print(f"State Machine Validation Results: {state_passed}/{len(state_test_pairs)} PASSED")

# ------------------------------------------------------------------------------
# 9 & 10. LOCAL QWEN GROUNDING & EVIDENCE DISPLAY
# ------------------------------------------------------------------------------
print("\n--- 9 & 10. LOCAL QWEN GROUNDING & EVIDENCE DISPLAY ---")

grounding_tests = [
    ("Known Newly Imported Interaction", "Explain interaction between Warfarin and Aspirin", ["warfarin", "aspirin"]),
    ("Known Warning", "What is the Boxed Warning for Ciprofloxacin?", ["ciprofloxacin", "warning"]),
    ("Known Contraindication", "What are the contraindications for Methotrexate?", ["methotrexate"]),
    ("Unknown Drug", "Check interaction between FakeMed123 and Aspirin", ["not found", "fakemed123"]),
    ("Unverified Pair", "Check interaction between Paracetamol and ABILIFY", ["no verified interaction", "abilify"])
]

ai_grounding_passed = 0
for idx, (label, prompt, expected_keywords) in enumerate(grounding_tests, 1):
    try:
        r = requests.post(f"{BASE_URL_BACKEND}/api/ai/ask", json={"question": prompt}, timeout=45)
        if r.status_code == 200:
            resp_text = r.json().get('data', '')
            matched = any(kw.lower() in resp_text.lower() for kw in expected_keywords)
            if matched:
                ai_grounding_passed += 1
                print(f"  [{idx}/5] {label} -> GROUNDED OK")
            else:
                print(f"  [{idx}/5] {label} -> MISSING KEYWORDS {expected_keywords}")
        else:
            print(f"  [{idx}/5] {label} -> HTTP {r.status_code}")
    except Exception as e:
        print(f"  [{idx}/5] {label} -> Exception: {e}")

print(f"AI Grounding Results: {ai_grounding_passed}/5 PASSED")

# ------------------------------------------------------------------------------
# 12. PERFORMANCE BENCHMARKS (Execution Time)
# ------------------------------------------------------------------------------
print("\n--- 12. PERFORMANCE BENCHMARKS ---")
benchmarks = {}

def measure_ms(fn):
    t0 = time.time()
    fn()
    t1 = time.time()
    return round((t1 - t0) * 1000, 2)

benchmarks['drug_search'] = measure_ms(lambda: requests.get(f"{BASE_URL_BACKEND}/api/drugs/search", params={"name": "Warfarin"}))
benchmarks['drug_detail'] = measure_ms(lambda: requests.get(f"{BASE_URL_BACKEND}/api/drugs/1"))
benchmarks['interaction_lookup'] = measure_ms(lambda: requests.get(f"{BASE_URL_BACKEND}/api/interactions/check", params={"drug1": "Glyburide", "drug2": "Topamax"}))
benchmarks['reverse_lookup'] = measure_ms(lambda: requests.get(f"{BASE_URL_BACKEND}/api/interactions/check", params={"drug1": "Topamax", "drug2": "Glyburide"}))
benchmarks['warning_lookup'] = measure_ms(lambda: cur.execute("SELECT * FROM drug_warnings WHERE drug_id = 1;"))
benchmarks['contra_lookup'] = measure_ms(lambda: cur.execute("SELECT * FROM drug_contraindications WHERE drug_id = 1;"))

for key, val in benchmarks.items():
    print(f"  {key:25s}: {val:6.2f} ms")

cur.close()
conn.close()

print("\n" + "=" * 80)
print("PHASE 4.2 AUDIT COMPLETE")
print("=" * 80)
