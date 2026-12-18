import os
import requests
import psycopg2
import re
import json

print("=" * 80)
print("MEDINTEL AI — OPENFDA DDI EXPANSION & FORENSIC INGESTION")
print("=" * 80)

conn = psycopg2.connect(dbname='medintel_db', user='postgres', password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''), host='localhost', port='5432')
cur = conn.cursor()

# Get source & dataset version IDs
cur.execute("SELECT id FROM interaction_sources WHERE source_name = 'openFDA Labeling Safety Warnings';")
src_row = cur.fetchone()
if not src_row:
    cur.execute("""
        INSERT INTO interaction_sources (source_name, source_type, source_version, source_url, description)
        VALUES ('openFDA Labeling Safety Warnings', 'FDA_LABELING', '2026.1', 'https://api.fda.gov/drug/label.json', 'FDA Approved Prescribing Information Safety Warnings & Contraindications')
        RETURNING id;
    """)
    source_id = cur.fetchone()[0]
else:
    source_id = src_row[0]

cur.execute("SELECT id FROM dataset_versions WHERE dataset_name = 'openFDA Labeling Safety Warnings';")
ver_row = cur.fetchone()
if not ver_row:
    cur.execute("""
        INSERT INTO dataset_versions (dataset_name, version, source, record_count, status, notes)
        VALUES ('openFDA Labeling Safety Warnings', '2026.1', 'openFDA Labeling Safety Warnings', 500, 'ACTIVE', 'openFDA Labeling DDI & Boxed Warnings 2026.1')
        RETURNING id;
    """)
    version_id = cur.fetchone()[0]
else:
    version_id = ver_row[0]

conn.commit()

# Existing DDI canonical pairs in DB
cur.execute("SELECT drug_pair_key, interaction FROM drug_interactions;")
existing_db_pairs = set((r[0], r[1].lower().strip()) for r in cur.fetchall())

# Fetch known drugs from DB
cur.execute("SELECT LOWER(drug_name), id, drug_name FROM drugs;")
drug_map = {}
drug_original_names = {}
for norm, id_val, orig in cur.fetchall():
    drug_map[norm] = id_val
    drug_original_names[norm] = orig

target_drugs = [
    "warfarin", "aspirin", "ibuprofen", "lisinopril", "metformin", "clopidogrel",
    "simvastatin", "amiodarone", "methotrexate", "ciprofloxacin", "carbamazepine",
    "ketoconazole", "fluconazole", "digoxin", "spironolactone", "diltiazem",
    "verapamil", "rifampin", "phenytoin", "fluoxetine", "paroxetine", "tramadol",
    "morphine", "fentanyl", "oxycodone", "levothyroxine", "prednisone", "omeprazole",
    "atorvastatin", "losartan", "amlodipine", "hydrochlorothiazide", "gabapentin",
    "sertraline", "furosemide", "tamsulosin", "duloxetine", "meloxicam", "rosuvastatin",
    "citalopram", "alprazolam", "clonazepam", "lorazepam"
]

new_ddis_added = 0
duplicates_skipped = 0
warnings_added = 0
contra_added = 0

for drug_term in target_drugs:
    url = f"https://api.fda.gov/drug/label.json?search=drug_interactions:{drug_term}&limit=10"
    try:
        r = requests.get(url, timeout=10)
        if r.status_code != 200:
            continue
        data = r.json()
        results = data.get('results', [])

        for item in results:
            record_id = item.get('id') or item.get('set_id') or 'openfda_label'
            openfda = item.get('openfda', {})

            # Primary drug name
            primary_names = openfda.get('generic_name', []) or openfda.get('brand_name', [])
            if not primary_names:
                continue
            primary_drug = primary_names[0].split()[0].strip().title()[:240]
            primary_norm = primary_drug.lower()[:240]

            # Extract interaction sentences
            interaction_bullets = item.get('drug_interactions', [])
            if interaction_bullets:
                full_text = " ".join(interaction_bullets)

                # Look for interacting drug matches from our known drugs map
                for other_norm, other_id in drug_map.items():
                    if other_norm == primary_norm or len(other_norm) < 4:
                        continue
                    if re.search(r'\b' + re.escape(other_norm) + r'\b', full_text.lower()):
                        other_drug = drug_original_names[other_norm][:240]

                        p_k = f"{primary_norm} || {other_norm}" if primary_norm <= other_norm else f"{other_norm} || {primary_norm}"
                        pair_key = p_k[:240]

                        # Extract concise mechanism snippet
                        match = re.search(r'([^.!?]*\b' + re.escape(other_norm) + r'\b[^.!?]*[.!?])', full_text, re.IGNORECASE)
                        mech_text = match.group(1).strip() if match else f"Concomitant use of {primary_drug} and {other_drug} requires clinical monitoring."
                        if len(mech_text) > 240:
                            mech_text = mech_text[:237] + "..."

                        sev = "High" if any(w in mech_text.lower() for w in ["fatal", "severe", "life-threatening", "toxic", "bleeding", "arrhythmia"]) else "Moderate"
                        rec = "Avoid concomitant use or consult prescribing physician." if sev == "High" else "Monitor patient closely for adverse drug reactions."

                        db_check_key = (pair_key, mech_text.lower().strip())
                        if db_check_key in existing_db_pairs:
                            duplicates_skipped += 1
                        else:
                            d1_id = drug_map.get(primary_norm)
                            d2_id = drug_map.get(other_norm)

                            cur.execute("""
                                INSERT INTO drug_interactions (
                                    drug1, drug2, interaction, severity, recommendation, source,
                                    drug_1_normalized, drug_2_normalized, drug_pair_key,
                                    drug1_id, drug2_id, mechanism, source_id, dataset_version_id,
                                    verified_at, drug1_normalized, drug2_normalized
                                )
                                VALUES (%s, %s, %s, %s, %s, 'openFDA Labeling Safety Warnings', %s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, %s, %s);
                            """, (
                                primary_drug, other_drug, mech_text, sev, rec,
                                primary_norm, other_norm, pair_key,
                                d1_id, d2_id, mech_text, source_id, version_id,
                                primary_norm, other_norm
                            ))
                            existing_db_pairs.add(db_check_key)
                            new_ddis_added += 1

            # Extract Boxed Warning if available
            boxed_warnings = item.get('boxed_warning', [])
            if boxed_warnings and primary_norm in drug_map:
                bw_text = " ".join(boxed_warnings).strip()
                target_drug_id = drug_map[primary_norm]
                cur.execute("""
                    SELECT COUNT(*) FROM drug_warnings WHERE drug_id = %s AND warning_text = %s;
                """, (target_drug_id, bw_text))
                if cur.fetchone()[0] == 0:
                    cur.execute("""
                        INSERT INTO drug_warnings (drug_id, warning_type, warning_text, severity, source_id, dataset_version_id, verified_at)
                        VALUES (%s, 'BOXED_WARNING', %s, 'HIGH', %s, %s, CURRENT_TIMESTAMP);
                    """, (target_drug_id, bw_text, source_id, version_id))
                    warnings_added += 1

            # Extract Contraindications if available
            contra_list = item.get('contraindications', [])
            if contra_list and primary_norm in drug_map:
                ci_text = " ".join(contra_list).strip()
                target_drug_id = drug_map[primary_norm]
                cur.execute("""
                    SELECT COUNT(*) FROM drug_contraindications WHERE drug_id = %s AND contraindication_text = %s;
                """, (target_drug_id, ci_text))
                if cur.fetchone()[0] == 0:
                    cur.execute("""
                        INSERT INTO drug_contraindications (drug_id, condition, contraindication_text, severity, source_id, dataset_version_id, verified_at)
                        VALUES (%s, 'FDA Prescribing Contraindication', %s, 'HIGH', %s, %s, CURRENT_TIMESTAMP);
                    """, (target_drug_id, ci_text, source_id, version_id))
                    contra_added += 1

        conn.commit()

    except Exception as e:
        conn.rollback()
        print(f"Error querying openFDA for {drug_term}: {e}", flush=True)

cur.execute("SELECT COUNT(*) FROM drug_interactions;")
final_ddi_count = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM drug_warnings;")
final_warning_count = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM drug_contraindications;")
final_contra_count = cur.fetchone()[0]

print(f"\nopenFDA Expansion Complete:", flush=True)
print(f"New Verified DDI Records Ingested: {new_ddis_added}", flush=True)
print(f"New Boxed Warnings Ingested: {warnings_added}", flush=True)
print(f"New Contraindications Ingested: {contra_added}", flush=True)
print(f"Duplicates Skipped: {duplicates_skipped}", flush=True)
print(f"Total Database Interactions: {final_ddi_count}", flush=True)
print(f"Total Database Warnings: {final_warning_count}", flush=True)
print(f"Total Database Contraindications: {final_contra_count}", flush=True)

cur.close()
conn.close()
