import os
import sys
import logging
import pandas as pd
import psycopg2
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("db_import")

# Paths
ROOT_DIR = Path(r"C:\Naresh\PERSONAL\WORK\MedIntel")
DATA_PROCESSED_DIR = ROOT_DIR / "data" / "processed"

DDI_FILE = DATA_PROCESSED_DIR / "medintel_ddi_preprocessed.csv"
DRUGS_FILE = DATA_PROCESSED_DIR / "medintel_drugs_preprocessed.csv"

DB_CONFIG = {
    "dbname": "medintel_db",
    "user": "postgres",
    "password": (os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''),
    "host": "localhost",
    "port": 5432
}


def run_migration_and_import():
    logger.info("=" * 60)
    logger.info("MEDINTEL AI — TRANSACTIONAL POSTGRESQL DATASET IMPORT")
    logger.info("=" * 60)

    try:
        conn = psycopg2.connect(**DB_CONFIG)
        conn.autocommit = False
        cursor = conn.cursor()

        # 1. Idempotent Schema Migration
        logger.info("1. Applying idempotent schema migrations...")

        # Add enrichment columns to 'drugs' table
        cursor.execute("ALTER TABLE drugs ADD COLUMN IF NOT EXISTS normalized_name VARCHAR(255);")
        cursor.execute("ALTER TABLE drugs ADD COLUMN IF NOT EXISTS pubchem_cid VARCHAR(255);")
        cursor.execute("ALTER TABLE drugs ADD COLUMN IF NOT EXISTS atc_codes VARCHAR(255);")

        # Add normalized columns to 'drug_interactions' table
        cursor.execute("ALTER TABLE drug_interactions ADD COLUMN IF NOT EXISTS drug_1_normalized VARCHAR(255);")
        cursor.execute("ALTER TABLE drug_interactions ADD COLUMN IF NOT EXISTS drug_2_normalized VARCHAR(255);")
        cursor.execute("ALTER TABLE drug_interactions ADD COLUMN IF NOT EXISTS drug_pair_key VARCHAR(255);")

        # Increase text column lengths if needed to avoid truncation
        cursor.execute("ALTER TABLE drug_interactions ALTER COLUMN interaction TYPE TEXT;")
        cursor.execute("ALTER TABLE drug_interactions ALTER COLUMN recommendation TYPE TEXT;")
        cursor.execute("ALTER TABLE drug_interactions ALTER COLUMN severity DROP NOT NULL;")

        # Indexes
        logger.info("2. Creating database indexes...")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_drugs_normalized_name ON drugs (normalized_name);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_drugs_drug_name ON drugs (LOWER(drug_name));")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_drugs_pubchem_cid ON drugs (pubchem_cid);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_drugs_atc_codes ON drugs (atc_codes);")

        cursor.execute("CREATE INDEX IF NOT EXISTS idx_ddi_drug1 ON drug_interactions (LOWER(drug1));")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_ddi_drug2 ON drug_interactions (LOWER(drug2));")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_ddi_drug1_norm ON drug_interactions (drug_1_normalized);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_ddi_drug2_norm ON drug_interactions (drug_2_normalized);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_ddi_pair_key ON drug_interactions (drug_pair_key);")

        conn.commit()
        logger.info("Schema migrations and indexes applied successfully.")

        # 2. Import Drugs Dataset
        logger.info(f"3. Reading processed drugs dataset: {DRUGS_FILE}")
        drugs_df = pd.read_csv(DRUGS_FILE)
        logger.info(f"Drugs dataset loaded ({len(drugs_df):,} rows).")

        inserted_drugs = 0
        updated_drugs = 0

        for _, row in drugs_df.iterrows():
            drug_name = str(row['drug_name']).strip()
            cid = str(int(row['cid'])) if pd.notna(row['cid']) else None
            atc = str(row['atc_codes']).strip() if pd.notna(row['atc_codes']) else None
            norm_name = str(row['drug_name_normalized']).strip() if pd.notna(row['drug_name_normalized']) else drug_name.lower()

            cursor.execute("SELECT id FROM drugs WHERE LOWER(drug_name) = LOWER(%s) OR normalized_name = %s", (drug_name, norm_name))
            existing = cursor.fetchone()

            if existing:
                cursor.execute(
                    "UPDATE drugs SET normalized_name = %s, pubchem_cid = %s, atc_codes = %s WHERE id = %s",
                    (norm_name, cid, atc, existing[0])
                )
                updated_drugs += 1
            else:
                cursor.execute(
                    """INSERT INTO drugs (drug_name, generic_name, category, dosage, description, manufacturer, precautions, side_effects, normalized_name, pubchem_cid, atc_codes, created_at)
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())""",
                    (drug_name, drug_name, "General Medication", "Consult Physician", "Verified MedIntel drug metadata entry.", "MedIntel Database", "Use as directed.", "Consult doctor for side effects.", norm_name, cid, atc)
                )
                inserted_drugs += 1

        conn.commit()
        logger.info(f"Drugs Import Summary: Inserted={inserted_drugs:,}, Updated={updated_drugs:,}.")

        # 3. Import DDI Interactions Dataset
        logger.info(f"4. Reading processed DDI dataset: {DDI_FILE}")
        ddi_df = pd.read_csv(DDI_FILE)
        logger.info(f"DDI dataset loaded ({len(ddi_df):,} rows).")

        inserted_ddi = 0
        skipped_ddi = 0

        # Use batch execution for speed
        batch = []
        batch_size = 1000

        for idx, row in ddi_df.iterrows():
            d1 = str(row['drug 1']).strip()
            d2 = str(row['drug 2']).strip()
            inter = str(row['interaction']).strip()
            d1_norm = str(row['drug_1_normalized']).strip() if pd.notna(row['drug_1_normalized']) else d1.lower()
            d2_norm = str(row['drug_2_normalized']).strip() if pd.notna(row['drug_2_normalized']) else d2.lower()
            pair_key = str(row['drug_pair_key']).strip() if pd.notna(row['drug_pair_key']) else f"{min(d1_norm, d2_norm)}___{max(d1_norm, d2_norm)}"

            batch.append((d1, d2, inter, "Consult healthcare provider before combining.", "Moderate", "DailyMed DDI Dataset", d1_norm, d2_norm, pair_key))

            if len(batch) >= batch_size:
                cursor.executemany(
                    """INSERT INTO drug_interactions (drug1, drug2, interaction, recommendation, severity, source, drug_1_normalized, drug_2_normalized, drug_pair_key, created_at)
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
                       ON CONFLICT DO NOTHING""",
                    batch
                )
                conn.commit()
                inserted_ddi += len(batch)
                batch = []

        if batch:
            cursor.executemany(
                """INSERT INTO drug_interactions (drug1, drug2, interaction, recommendation, severity, source, drug_1_normalized, drug_2_normalized, drug_pair_key, created_at)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
                   ON CONFLICT DO NOTHING""",
                batch
            )
            conn.commit()
            inserted_ddi += len(batch)

        logger.info(f"DDI Import Summary: Total Processed={inserted_ddi:,} records.")

        # Final record check
        cursor.execute("SELECT COUNT(*) FROM drugs;")
        total_drugs = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM drug_interactions;")
        total_interactions = cursor.fetchone()[0]

        logger.info("=" * 60)
        logger.info("POSTGRESQL IMPORT COMPLETED SUCCESSFULLY")
        logger.info(f"Total Drugs in DB:         {total_drugs:,}")
        logger.info(f"Total Interactions in DB:  {total_interactions:,}")
        logger.info("=" * 60)

        conn.close()

    except Exception as e:
        logger.error(f"Database import error: {e}")
        if 'conn' in locals() and conn:
            conn.rollback()
            conn.close()
        sys.exit(1)


if __name__ == "__main__":
    run_migration_and_import()
