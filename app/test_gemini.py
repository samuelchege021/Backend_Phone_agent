from google import genai
from dotenv import load_dotenv
import os

load_dotenv()  # reads your .env file

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Say hello and confirm you're working, in one sentence."
)

print(response.text)