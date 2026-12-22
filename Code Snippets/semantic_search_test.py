from openai import OpenAI
from dotenv import load_dotenv

import os
import numpy as np

load_dotenv() #by default it will look for .env file in the current directory

client = OpenAI(
    base_url=os.getenv("Base_URL"),
    api_key=os.getenv("API_KEY")
)

def get_embedding(text):
    response =  client.embeddings.create(
        model=os.getenv("EMBED_MODEL"),
        input=text,
    )
    return response.data[0].embedding


def cosine_similarity(A,B):
    dotProd=np.dot(A,B)
    normA=np.linalg.norm(A)
    normB=np.linalg.norm(B)
    return dotProd/(normA*normB)


text1="Python is a programming language"
text2="Python is used to write AI related code snippets"
text3="I love to play football"

embedding1 = get_embedding(text1)
embedding2 = get_embedding(text2)
embedding3 = get_embedding(text3)

similarity12 = cosine_similarity(embedding1, embedding2)
similarity13 = cosine_similarity(embedding1, embedding3)

print(f"Similarity between text1 and text2: {similarity12:.4f}")
print(f"Similarity between text1 and text3: {similarity13:.4f}")
