# retrieve.py
from google import genai
from google.genai import types as genai_types
from dotenv import load_dotenv
import os
import psycopg2
from pgvector.psycopg2 import register_vector
from pgvector import Vector

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
EMBEDDING_MODEL = "gemini-embedding-001"

# def get_connection():
#     conn = psycopg2.connect(
#         host=os.environ["DB_HOST"],
#         port=os.environ["DB_PORT"],
#         dbname=os.environ["DB_NAME"],
#         user=os.environ["DB_USER"],
#         password=os.environ["DB_PASSWORD"],
#     )
#     register_vector(conn)
#     return conn
def get_connection():
    conn = psycopg2.connect(os.environ["SUPABASE_DATABASE_URL"])
    register_vector(conn)
    return conn 
def embed_query(text):
    result = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=genai_types.EmbedContentConfig(task_type="RETRIEVAL_QUERY")
    )
    return result.embeddings[0].values

def retrieve(query, top_k=3):
    query_vector = Vector(embed_query(query))

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT id, type, text, metadata, 1 - (embedding <=> %s) AS similarity
        FROM knowledge_chunks
        ORDER BY embedding <=> %s
        LIMIT %s
        """,
        (query_vector, query_vector, top_k),
    )
    rows = cur.fetchall()
    cur.close()
    conn.close()

    results = []
    for row in rows:
        chunk_id, chunk_type, text, metadata, similarity = row
        chunk = {"id": chunk_id, "type": chunk_type, "text": text, "metadata": metadata}
        results.append((similarity, chunk))

    return results

if __name__ == "__main__":
    test_query = "Which phone has the best camera?"
    results = retrieve(test_query)

    print(f"Query: {test_query}\n")
    for score, chunk in results:
        print(f"Score: {score:.3f} | {chunk['id']} | {chunk['text']}")