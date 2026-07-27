# migrate_to_supabase.py
import json
import os
import psycopg2
from psycopg2.extras import Json
from pgvector.psycopg2 import register_vector
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(os.environ["SUPABASE_DATABASE_URL"])
register_vector(conn)
cur = conn.cursor()

with open("vector_index.json") as f:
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
        (chunk["id"], chunk["type"], chunk["text"], Json(chunk["metadata"]), chunk["embedding"]),
    )
    print(f"Inserted: {chunk['id']}")

conn.commit()
cur.close()
conn.close()
print("Migration complete.")