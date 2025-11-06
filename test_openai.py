# test_openai.py
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # loads .env in the same folder
key = os.getenv("OPENAI_API_KEY")
print("OPENAI_API_KEY loaded:", bool(key))

client = OpenAI(api_key=key)
models = client.models.list()
print("Models:")
for m in models.data:
    print("-", m.id)
