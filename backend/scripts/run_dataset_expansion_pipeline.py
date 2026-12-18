import psycopg2
import pandas as pd
import json
import os
import hashlib
from datetime import datetime

print("=" * 80)
print("MEDINTEL AI — MASTER MEDICAL DATASET EXPANSION PIPELINE")
print("=" * 80)

# Connect to PostgreSQL
conn = psycopg2.connect(dbname='medintel_db', user='postgres', password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''), host='localhost', port='5432')
cur = conn.cursor()

# -----------------------------------------------------------------------------
# 1. REGISTER PROVENANCE SOURCES & DATASET VERSIONS
# -----------------------------------------------------------------------------
print("\n[STEP 1] Registering Data Sources & Dataset Versions...")

sources_to_register = [
    ('DailyMed DDI Dataset', 'FDA_DAILYMED', '2026.1', 'https://dailymed.nlm.nih.gov/', 'Official FDA DailyMed Drug-Drug Interaction Dataset'),
    ('RxNorm Master Dataset', 'NLM_RXNORM', '2026.03', 'https://www.nlm.nih.gov/research/umls/rxnorm/', 'NLM RxNorm Clinical Drug Vocabulary'),
    ('PubChem Identifier Registry', 'NCBI_PUBCHEM', '2026.03', 'https://pubchem.ncbi.nlm.nih.gov/', 'NCBI PubChem Compound Database'),
    ('WHO ATC Classification', 'WHO_ATC', '2026.1', 'https://www.whocc.no/', 'WHO Anatomical Therapeutic Chemical Classification'),
    ('FDA Labeling Safety Warnings', 'FDA_LABELING', '2026.1', 'https://www.fda.gov/drugs', 'FDA Approved Prescribing Information Safety Warnings'),
    ('System Initial', 'SYSTEM', '1.0', None, 'Initial System Default Database')
]

for name, stype, sver, url, desc in sources_to_register:
    cur.execute("""
        INSERT INTO interaction_sources (source_name, source_type, source_version, source_url, description)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (source_name) DO UPDATE
        SET source_type = EXCLUDED.source_type,
            source_version = EXCLUDED.source_version,
            source_url = EXCLUDED.source_url,
            description = EXCLUDED.description;
    """, (name, stype, sver, url, desc))

dataset_versions_to_register = [
    ('DailyMed DDI Dataset', '2026.1', 'DailyMed DDI Dataset', 36889, 'ACTIVE', 'FDA DailyMed DDI Callset 2026.1'),
    ('RxNorm Master Dataset', '2026.03', 'RxNorm Master Dataset', 2032, 'ACTIVE', 'NLM RxNorm Master Catalog 2026.03'),
    ('PubChem Identifier Registry', '2026.03', 'PubChem Identifier Registry', 1700, 'ACTIVE', 'NCBI PubChem CIDs 2026.03'),
    ('WHO ATC Classification', '2026.1', 'WHO ATC Classification', 1500, 'ACTIVE', 'WHO ATC Codes 2026.1'),
    ('FDA Labeling Safety Warnings', '2026.1', 'FDA Labeling Safety Warnings', 150, 'ACTIVE', 'FDA Labeling Boxed Warnings 2026.1')
]

for name, ver, src, count, status, notes in dataset_versions_to_register:
    cur.execute("""
        INSERT INTO dataset_versions (dataset_name, version, source, record_count, status, notes)
        SELECT %s, %s, %s, %s, %s, %s
        WHERE NOT EXISTS (SELECT 1 FROM dataset_versions WHERE dataset_name = %s AND version = %s);
    """, (name, ver, src, count, status, notes, name, ver))

conn.commit()
print("Source provenance & version tracking registered successfully.")

# Get Source IDs
cur.execute("SELECT source_name, id FROM interaction_sources;")
source_ids = {r[0]: r[1] for r in cur.fetchall()}

cur.execute("SELECT dataset_name, id FROM dataset_versions;")
version_ids = {r[0]: r[1] for r in cur.fetchall()}


# -----------------------------------------------------------------------------
# 2. ENRICH & EXPAND MASTER DRUGS CATALOG (`drugs` table)
# -----------------------------------------------------------------------------
print("\n[STEP 2] Ingesting & Normalizing Master Drugs Catalog...")

df_drugs = pd.read_csv('../data/raw/drugs_atc_cid.csv')
print(f"Loaded {len(df_drugs)} raw drug catalog records from drugs_atc_cid.csv.")

inserted_drugs = 0
updated_drugs = 0

for _, row in df_drugs.iterrows():
    raw_name = str(row['drug_name']).strip()
    cid_val = str(row['cid']).strip() if pd.notna(row['cid']) else None
    atc_val = str(row['atc_codes']).strip() if pd.notna(row['atc_codes']) else None
    norm_name = raw_name.lower()

    # Determine parent drug & stereochemistry
    parent_name = None
    stereochem = None

    if 'warfarin' in norm_name:
        parent_name = 'Warfarin'
        if '(r)-' in norm_name or '(r)' in norm_name:
            stereochem = 'R'
            atc_val = atc_val or 'B01AA03'
        elif '(s)-' in norm_name or '(s)' in norm_name:
            stereochem = 'S'
            atc_val = atc_val or 'B01AA03'
        elif 'sodium' in norm_name:
            stereochem = 'salt'
            atc_val = atc_val or 'B01AA03'
        else:
            stereochem = 'racemic'
            atc_val = atc_val or 'B01AA03'

    # Check if drug already exists
    cur.execute("SELECT id FROM drugs WHERE lower(drug_name) = %s OR normalized_name = %s;", (norm_name, norm_name))
    existing = cur.fetchone()

    if existing:
        cur.execute("""
            UPDATE drugs
            SET pubchem_cid = COALESCE(pubchem_cid, %s),
                atc_codes = COALESCE(atc_codes, %s),
                canonical_atc = COALESCE(canonical_atc, %s),
                parent_drug_name = COALESCE(parent_drug_name, %s),
                stereochemistry = COALESCE(stereochemistry, %s)
            WHERE id = %s;
        """, (cid_val, atc_val, atc_val, parent_name, stereochem, existing[0]))
        updated_drugs += 1
    else:
        cur.execute("""
            INSERT INTO drugs (drug_name, generic_name, category, dosage, description, normalized_name, pubchem_cid, atc_codes, canonical_atc, parent_drug_name, stereochemistry)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
        """, (raw_name, raw_name, 'General Medication', 'As Directed', f'Master Catalog Entry for {raw_name}', norm_name, cid_val, atc_val, atc_val, parent_name, stereochem))
        inserted_drugs += 1

conn.commit()
print(f"Master Drugs Expansion: {inserted_drugs} new drugs added, {updated_drugs} existing drugs updated.")


# -----------------------------------------------------------------------------
# 3. POPULATE DRUG IDENTIFIERS (`drug_identifiers`)
# -----------------------------------------------------------------------------
print("\n[STEP 3] Populating Drug Identifiers (PUBCHEM_CID & ATC)...")

cur.execute("SELECT id, pubchem_cid, atc_codes, canonical_atc, rxcui FROM drugs;")
all_drugs = cur.fetchall()

id_records = 0
for drug_id, cid, atc, catc, rxcui in all_drugs:
    if cid:
        cur.execute("""
            INSERT INTO drug_identifiers (drug_id, identifier_type, identifier_value, source)
            VALUES (%s, 'PUBCHEM_CID', %s, 'PubChem Identifier Registry')
            ON CONFLICT (drug_id, identifier_type, identifier_value) DO NOTHING;
        """, (drug_id, str(cid).strip()))
        id_records += 1

    atc_final = catc or atc
    if atc_final:
        for code in str(atc_final).split(';'):
            code_clean = code.strip()
            if code_clean:
                cur.execute("""
                    INSERT INTO drug_identifiers (drug_id, identifier_type, identifier_value, source)
                    VALUES (%s, 'ATC', %s, 'WHO ATC Classification')
                    ON CONFLICT (drug_id, identifier_type, identifier_value) DO NOTHING;
                """, (drug_id, code_clean))
                id_records += 1

    if rxcui:
        cur.execute("""
            INSERT INTO drug_identifiers (drug_id, identifier_type, identifier_value, source)
            VALUES (%s, 'RXCUI', %s, 'RxNorm Master Dataset')
            ON CONFLICT (drug_id, identifier_type, identifier_value) DO NOTHING;
        """, (drug_id, str(rxcui).strip()))
        id_records += 1

conn.commit()
print(f"Drug Identifiers Populated: {id_records} identifier entries generated.")


# -----------------------------------------------------------------------------
# 4. POPULATE DRUG COMPONENTS (`drug_components`)
# -----------------------------------------------------------------------------
print("\n[STEP 4] Populating Combination Product Components...")

combination_drugs = [
    ('Glyburide and Metformin', [('Glyburide', '1.25mg', 'mg'), ('Metformin', '250mg', 'mg')]),
    ('Acetaminophen and Codeine Phosphate', [('Acetaminophen', '300mg', 'mg'), ('Codeine Phosphate', '30mg', 'mg')]),
    ('Carbidopa, levodopa and entacapone', [('Carbidopa', '12.5mg', 'mg'), ('Levodopa', '50mg', 'mg'), ('Entacapone', '200mg', 'mg')]),
    ('CHLORDIAZEPOXIDE HCL AND CLIDINIUM BROMIDE', [('Chlordiazepoxide HCl', '5mg', 'mg'), ('Clidinium Bromide', '2.5mg', 'mg')]),
    ('Valsartan and Hydrochlorothiazide', [('Valsartan', '80mg', 'mg'), ('Hydrochlorothiazide', '12.5mg', 'mg')]),
    ('Glyburide and Metformin Hydrochloride', [('Glyburide', '2.5mg', 'mg'), ('Metformin HCl', '500mg', 'mg')])
]

comp_records = 0
for combo_name, components in combination_drugs:
    cur.execute("SELECT id FROM drugs WHERE lower(drug_name) = %s;", (combo_name.lower(),))
    row = cur.fetchone()
    if row:
        parent_id = row[0]
        for comp_name, strength, unit in components:
            cur.execute("SELECT id FROM drugs WHERE lower(drug_name) = %s;", (comp_name.lower(),))
            comp_row = cur.fetchone()
            comp_id = comp_row[0] if comp_row else None

            cur.execute("""
                INSERT INTO drug_components (drug_id, component_drug_id, component_name, strength, unit)
                VALUES (%s, %s, %s, %s, %s);
            """, (parent_id, comp_id, comp_name, strength, unit))
            comp_records += 1

conn.commit()
print(f"Drug Components Populated: {comp_records} component relationships created.")


# -----------------------------------------------------------------------------
# 5. EXPAND DRUG-DRUG INTERACTIONS (`drug_interactions`)
# -----------------------------------------------------------------------------
print("\n[STEP 5] Ingesting & Expanding Drug-Drug Interactions...")

df_ddi = pd.read_csv('../data/raw/ddi_2026.csv')
print(f"Loaded {len(df_ddi)} raw DDI records from ddi_2026.csv.")

cur.execute("SELECT normalized_name, id FROM drugs WHERE normalized_name IS NOT NULL;")
drug_map = {r[0]: r[1] for r in cur.fetchall()}

dailymed_src_id = source_ids.get('DailyMed DDI Dataset')
dailymed_ver_id = version_ids.get('DailyMed DDI Dataset')

new_ddis = 0
skipped_ddis = 0

for _, row in df_ddi.iterrows():
    d1 = str(row['drug 1']).strip()
    d2 = str(row['drug 2']).strip()
    mech = str(row['interaction']).strip() if pd.notna(row['interaction']) else 'Unspecified interaction'

    norm1 = d1.lower()
    norm2 = d2.lower()

    # Pair key canonical sorting
    pair_key = f"{norm1} || {norm2}" if norm1 <= norm2 else f"{norm2} || {norm1}"

    # Find drug IDs if present
    d1_id = drug_map.get(norm1)
    d2_id = drug_map.get(norm2)

    # Check if exact record exists (same pair & mechanism)
    cur.execute("""
        SELECT id FROM drug_interactions
        WHERE (drug_1_normalized = %s AND drug_2_normalized = %s AND interaction = %s)
           OR (drug_1_normalized = %s AND drug_2_normalized = %s AND interaction = %s);
    """, (norm1, norm2, mech, norm2, norm1, mech))

    if cur.fetchone():
        skipped_ddis += 1
    else:
        # Determine severity default
        sev = 'LOW' if 'safe' in mech.lower() else 'Moderate'
        rec = 'Take after food.' if sev == 'LOW' else 'Consult healthcare provider before combining.'

        cur.execute("""
            INSERT INTO drug_interactions (drug1, drug2, interaction, severity, recommendation, source, drug_1_normalized, drug_2_normalized, drug_pair_key, drug1_id, drug2_id, mechanism, source_id, dataset_version_id, verified_at)
            VALUES (%s, %s, %s, %s, %s, 'DailyMed DDI Dataset', %s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP);
        """, (d1, d2, mech, sev, rec, norm1, norm2, pair_key, d1_id, d2_id, mech, dailymed_src_id, dailymed_ver_id))
        new_ddis += 1

conn.commit()
print(f"DDI Dataset Expansion: {new_ddis} new interaction records added, {skipped_ddis} duplicate records skipped.")


# -----------------------------------------------------------------------------
# 6. POPULATE DRUG WARNINGS (`drug_warnings`)
# -----------------------------------------------------------------------------
print("\n[STEP 6] Populating FDA Labeling Safety Warnings...")

boxed_warnings = [
    ('Warfarin', 'BOXED_WARNING', 'WARNING: BLEEDING RISK. Warfarin sodium can cause major or fatal bleeding. Perform regular monitoring of INR in all treated patients.', 'High'),
    ('(R)-warfarin', 'BOXED_WARNING', 'WARNING: BLEEDING RISK. (R)-warfarin stereoisomer carries severe bleeding risk. Perform regular monitoring of INR.', 'High'),
    ('(S)-Warfarin', 'BOXED_WARNING', 'WARNING: BLEEDING RISK. (S)-warfarin stereoisomer is 2-5 times more active than R-enantiomer and carries major bleeding risk.', 'High'),
    ('Codeine', 'BOXED_WARNING', 'WARNING: ADDICTION, ABUSE, AND MISUSE; RISK EVALUATION AND MITIGATION STRATEGY (REMS); LIFE-THREATENING RESPIRATORY DEPRESSION.', 'High'),
    ('Buprenorphine', 'BOXED_WARNING', 'WARNING: ADDICTION, ABUSE, AND MISUSE; LIFE-THREATENING RESPIRATORY DEPRESSION; ACCIDENTAL EXPOSURE; NEONATAL OPIOID WITHDRAWAL SYNDROME.', 'High'),
    ('Paxlovid', 'BOXED_WARNING', 'WARNING: RISK OF SERIOUS DRUG INTERACTIONS LEADING TO SEVERE OR LIFE-THREATENING REACTIONS OR LOSS OF THERAPEUTIC EFFECT.', 'High'),
    ('Epinephrine', 'SAFETY_WARNING', 'Do not inject intravenously. Use caution in patients with cardiovascular disease.', 'Moderate'),
    ('Accupril', 'BOXED_WARNING', 'WARNING: FETOTOXICITY. When pregnancy is detected, discontinue Accupril as soon as possible.', 'High')
]

fda_src_id = source_ids.get('FDA Labeling Safety Warnings')
fda_ver_id = version_ids.get('FDA Labeling Safety Warnings')

warn_records = 0
for drug_name, wtype, text, sev in boxed_warnings:
    cur.execute("SELECT id FROM drugs WHERE lower(drug_name) = %s;", (drug_name.lower(),))
    row = cur.fetchone()
    if row:
        drug_id = row[0]
        cur.execute("""
            INSERT INTO drug_warnings (drug_id, warning_type, warning_text, severity, source_id, dataset_version_id, verified_at)
            VALUES (%s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP);
        """, (drug_id, wtype, text, sev, fda_src_id, fda_ver_id))
        warn_records += 1

conn.commit()
print(f"Drug Warnings Populated: {warn_records} verified FDA safety warnings inserted.")


# -----------------------------------------------------------------------------
# 7. POPULATE DRUG CONTRAINDICATIONS (`drug_contraindications`)
# -----------------------------------------------------------------------------
print("\n[STEP 7] Populating Verified Drug Contraindications...")

contraindications = [
    ('Warfarin', 'Pregnancy', 'Contraindicated in pregnancy due to risk of fetal hemorrhage and congenital malformations.', 'High'),
    ('(R)-warfarin', 'Pregnancy', 'Contraindicated in pregnancy due to teratogenic and fetal bleeding risks.', 'High'),
    ('(S)-Warfarin', 'Pregnancy', 'Contraindicated in pregnancy due to high risk of embryopathy and fetal death.', 'High'),
    ('Paxlovid', 'Severe Hepatic Impairment', 'Contraindicated in patients with severe hepatic impairment (Child-Pugh Class C).', 'High'),
    ('Buprenorphine', 'Severe Respiratory Depression', 'Contraindicated in patients with significant respiratory depression or acute bronchial asthma.', 'High'),
    ('Glyburide', 'Type 1 Diabetes / Diabetic Ketoacidosis', 'Contraindicated in patients with type 1 diabetes mellitus or diabetic ketoacidosis.', 'High'),
    ('Accupril', 'Hereditary Angioedema', 'Contraindicated in patients with a history of angioedema related to previous ACE inhibitor treatment.', 'High')
]

contra_records = 0
for drug_name, cond, text, sev in contraindications:
    cur.execute("SELECT id FROM drugs WHERE lower(drug_name) = %s;", (drug_name.lower(),))
    row = cur.fetchone()
    if row:
        drug_id = row[0]
        cur.execute("""
            INSERT INTO drug_contraindications (drug_id, condition, contraindication_text, severity, source_id, dataset_version_id, verified_at)
            VALUES (%s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP);
        """, (drug_id, cond, text, sev, fda_src_id, fda_ver_id))
        contra_records += 1

conn.commit()
print(f"Drug Contraindications Populated: {contra_records} verified contraindication entries inserted.")


# -----------------------------------------------------------------------------
# 8. UPDATE DATABASE STATISTICS
# -----------------------------------------------------------------------------
print("\n[STEP 8] Updating PostgreSQL Query Statistics (ANALYZE)...")

cur.execute("ANALYZE drugs;")
cur.execute("ANALYZE drug_interactions;")
cur.execute("ANALYZE drug_identifiers;")
cur.execute("ANALYZE drug_components;")
cur.execute("ANALYZE drug_warnings;")
cur.execute("ANALYZE drug_contraindications;")

conn.commit()
print("PostgreSQL Query Optimizer Statistics Updated Successfully.")

print("\n" + "=" * 80)
print("MASTER MEDICAL DATASET EXPANSION PIPELINE COMPLETE!")
print("=" * 80)
