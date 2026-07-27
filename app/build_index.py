# build_index.py

import types
from google.genai import types as genai_types
from google import genai
from dotenv import load_dotenv
import os
import json
import numpy as np
from phone_catalog import PHONES, FAQ
EMBEDDING_MODEL = "gemini-embedding-001"
load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def phone_to_text(phone):
    return (
        f"Phone: {phone['name']}. "
        f"Category: {phone['category']}. "
        f"Price: KES {phone['price']}. "
        f"Specs: {phone['specs']}"
        f"Image: {phone['image_url']}"
    )

def faq_to_text(faq):
    return f"Q: {faq['question']} A: {faq['answer']}"

# Build a list of chunks with metadata attached
chunks = []

for phone in PHONES:
    chunks.append({
        "id": phone["id"],
        "type": "phone",
        "text": phone_to_text(phone),
        "metadata": phone
    })

for faq in FAQ:
    chunks.append({
        "id": faq["id"],
        "type": "faq",
        "text": faq_to_text(faq),
        "metadata": faq
    })

print(f"Total chunks to embed: {len(chunks)}")

# Generate embeddings for each chunk
def embed_text(text):
    result = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=genai_types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT")
    )
    return result.embeddings[0].values

for chunk in chunks:
    chunk["embedding"] = embed_text(chunk["text"])
    print(f"Embedded: {chunk['id']} ({chunk['type']})")

# Save everything to a JSON file so we don't have to re-embed every time
with open("vector_index.json", "w") as f:
    json.dump(chunks, f)

print("\nDone. Saved to vector_index.json")