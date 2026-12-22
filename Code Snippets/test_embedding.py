from openai import OpenAI
from dotenv import load_dotenv

import os

load_dotenv() #by default it will look for .env file in the current directory

client = OpenAI(
    base_url=os.getenv("Base_URL"),
    api_key=os.getenv("API_KEY")
)

response =  client.embeddings.create(
    model=os.getenv("EMBED_MODEL"),
    input="I am a good boy"
)

# print(response.data[0].embedding)

for i,emb in enumerate(response.data):
    print(f"Embedding {i} length: {len(emb.embedding)}")
    print(emb.embedding[:5])