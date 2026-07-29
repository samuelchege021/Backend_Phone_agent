




# upload_images.py
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(os.environ["SUPABASE_DATABASE_URL"])
cur = conn.cursor()

# Map phone ID -> local image file path
IMAGE_FILES = {
    "P001": ("images/nova-x12.jpg", "image/jpeg"),
    "P002": ("images/nova-x12-pro.jpg", "image/jpeg"),
    "P003": ("images/orbit-lite.jpg", "image/jpeg"),
}

for phone_id, (filepath, mime_type) in IMAGE_FILES.items():
    with open(filepath, "rb") as f:
        image_bytes = f.read()

    cur.execute(
        """
        UPDATE knowledge_chunks
        SET image_data = %s, image_mime = %s
        WHERE id = %s
        """,
        (psycopg2.Binary(image_bytes), mime_type, phone_id),
    )
    print(f"Uploaded image for {phone_id} ({len(image_bytes)} bytes)")

conn.commit()
cur.close()
conn.close()
print("\nDone. Images stored in Postgres.")







# # upload_images.py
# import os
# import psycopg2
# from dotenv import load_dotenv

# load_dotenv()

# conn = psycopg2.connect(
#     host=os.environ["DB_HOST"],
#     port=os.environ["DB_PORT"],
#     dbname=os.environ["DB_NAME"],
#     user=os.environ["DB_USER"],
#     password=os.environ["DB_PASSWORD"],
# )
# cur = conn.cursor()

# # Map phone ID -> local image file path
# IMAGE_FILES = {
#     "P001": ("images/nova-x12.jpg", "image/jpeg"),
#     "P002": ("images/nova-x12-pro.jpg", "image/jpeg"),
#     "P003": ("images/orbit-lite.jpg", "image/jpeg"),
# }

# for phone_id, (filepath, mime_type) in IMAGE_FILES.items():
#     with open(filepath, "rb") as f:
#         image_bytes = f.read()

#     cur.execute(
#         """
#         UPDATE knowledge_chunks
#         SET image_data = %s, image_mime = %s
#         WHERE id = %s
#         """,
#         (psycopg2.Binary(image_bytes), mime_type, phone_id),
#     )
#     print(f"Uploaded image for {phone_id} ({len(image_bytes)} bytes)")

# conn.commit()
# cur.close()
# conn.close()
# print("\nDone. Images stored in Postgres.")