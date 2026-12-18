import os
import psycopg2
import json

conn = psycopg2.connect(dbname='medintel_db', user='postgres', password=(os.getenv('DB_PASSWORD') or os.getenv('SPRING_DATASOURCE_PASSWORD') or ''), host='localhost', port='5432')
cur = conn.cursor()

tables = [
    'drugs', 'drug_interactions', 'drug_identifiers', 'drug_components',
    'drug_warnings', 'drug_contraindications', 'interaction_sources',
    'drug_sources', 'dataset_versions', 'users', 'user_medications',
    'interaction_checks', 'interaction_check_items', 'ai_conversations',
    'ai_messages', 'ai_message_evidence'
]

counts = {}
for t in tables:
    try:
        cur.execute(f'SELECT COUNT(*) FROM "{t}";')
        counts[t] = cur.fetchone()[0]
    except Exception as e:
        counts[t] = f"Error: {e}"

print("POSTGRESQL TABLE ROW COUNTS:")
print(json.dumps(counts, indent=2))
