# migrate_to_postgres.py
import json
import os
import psycopg2
from pgvector.psycopg2 import register_vector
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    host=os.environ["DB_HOST"],
    port=os.environ["DB_PORT"],
    dbname=os.environ["DB_NAME"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
)
register_vector(conn)
cur = conn.cursor()

with open("vector_index.json", "r") as f:
    chunks = json.load(f)

for chunk in chunks:
    cur.execute(
        """
        INSERT INTO knowledge_chunks (id, type, text, metadata, embedding)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (id) DO UPDATE SET
            type = EXCLUDED.type,
            text = EXCLUDED.text,
            metadata = EXCLUDED.metadata,
            embedding = EXCLUDED.embedding
        """,
        (
            chunk["id"],
            chunk["type"],
            chunk["text"],
            json.dumps(chunk["metadata"]),
            chunk["embedding"],
        ),
    )
    print(f"Inserted: {chunk['id']}")

conn.commit()
cur.close()
conn.close()
print("\nDone. All chunks migrated to Postgres.")