import os
import psycopg2
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("stereochemistry_migration")

DB_CONFIG = {
    "dbname": "medintel_db",
    "user": "postgres",
    "password": (os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''),
    "host": "localhost",
    "port": 5432
}

def migrate_stereochemistry():
    logger.info("=" * 60)
    logger.info("MEDINTEL AI — STEREOCHEMISTRY MIGRATION")
    logger.info("=" * 60)

    try:
        conn = psycopg2.connect(**DB_CONFIG)
        conn.autocommit = False
        cursor = conn.cursor()

        # 1. Add Columns Idempotently
        logger.info("1. Adding stereochemistry metadata columns to drugs table...")
        cursor.execute("ALTER TABLE drugs ADD COLUMN IF NOT EXISTS parent_drug_name VARCHAR(255);")
        cursor.execute("ALTER TABLE drugs ADD COLUMN IF NOT EXISTS stereochemistry VARCHAR(50);")
        cursor.execute("ALTER TABLE drugs ADD COLUMN IF NOT EXISTS canonical_atc VARCHAR(50);")

        # 2. Add Indexes Idempotently
        logger.info("2. Creating indexes for parent drug lookup...")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_drugs_parent_name ON drugs (LOWER(parent_drug_name));")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_drugs_canonical_atc ON drugs (canonical_atc);")

        conn.commit()

        # 3. Populate Verified Warfarin Entries
        logger.info("3. Populating stereochemistry metadata for verified Warfarin entries...")

        warfarin_updates = [
            ("(r)-warfarin", "Warfarin", "R", "B01AA03"),
            ("(s)-warfarin", "Warfarin", "S", "B01AA03"),
            ("warfarin", "Warfarin", "racemic", "B01AA03"),
            ("warfarin sodium", "Warfarin", "salt", "B01AA03"),
        ]

        for norm_name, parent, stereo, atc in warfarin_updates:
            cursor.execute(
                """UPDATE drugs
                   SET parent_drug_name = %s, stereochemistry = %s, canonical_atc = %s
                   WHERE LOWER(drug_name) = %s OR normalized_name = %s""",
                (parent, stereo, atc, norm_name, norm_name)
            )
            logger.info(f"Updated '{norm_name}' -> parent={parent}, stereo={stereo}, atc={atc} ({cursor.rowcount} rows)")

        # 4. Auto-detect other stereochemical forms in drugs table (e.g., (R)-, (S)-, (D)-, (L)-)
        logger.info("4. Auto-detecting additional stereochemical entries in drugs table...")
        cursor.execute("SELECT id, drug_name, normalized_name, atc_codes FROM drugs WHERE parent_drug_name IS NULL")
        unmapped = cursor.fetchall()

        auto_count = 0
        for d_id, d_name, n_name, atc in unmapped:
            name_str = d_name or n_name or ""
            name_lower = name_str.lower().strip()

            stereo_code = None
            parent_name = None

            if name_lower.startswith("(r)-") or name_lower.startswith("r-"):
                stereo_code = "R"
                parent_name = name_str[4:].strip().title()
            elif name_lower.startswith("(s)-") or name_lower.startswith("s-"):
                stereo_code = "S"
                parent_name = name_str[4:].strip().title()
            elif name_lower.startswith("(d)-") or name_lower.startswith("d-"):
                stereo_code = "D"
                parent_name = name_str[4:].strip().title()
            elif name_lower.startswith("(l)-") or name_lower.startswith("l-"):
                stereo_code = "L"
                parent_name = name_str[4:].strip().title()

            if stereo_code and parent_name:
                cursor.execute(
                    "UPDATE drugs SET parent_drug_name = %s, stereochemistry = %s, canonical_atc = %s WHERE id = %s",
                    (parent_name, stereo_code, atc, d_id)
                )
                auto_count += 1

        conn.commit()
        logger.info(f"Auto-detected and updated {auto_count} additional stereochemical drug entries.")

        # Verification query
        cursor.execute("""
            SELECT id, drug_name, parent_drug_name, stereochemistry, canonical_atc, pubchem_cid
            FROM drugs
            WHERE LOWER(drug_name) LIKE '%warfarin%' OR parent_drug_name = 'Warfarin'
        """)
        rows = cursor.fetchall()
        logger.info("Verified Warfarin Entries in DB:")
        for r in rows:
            logger.info(f"  ID {r[0]}: '{r[1]}' -> parent='{r[2]}', stereo='{r[3]}', atc='{r[4]}', cid='{r[5]}'")

        logger.info("=" * 60)
        logger.info("STEREOCHEMISTRY MIGRATION COMPLETED SUCCESSFULLY")
        logger.info("=" * 60)

        conn.close()

    except Exception as e:
        logger.error(f"Migration failed: {e}", exc_info=True)
        if 'conn' in locals() and conn:
            conn.rollback()
            conn.close()
        sys.exit(1)


if __name__ == "__main__":
    migrate_stereochemistry()
