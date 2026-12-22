import os
from unittest import result
from unittest import result
import numpy as np

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv() #by default it will look for .env file in the current directory

client= OpenAI(
    base_url=os.getenv("Base_URL"),
    api_key=os.getenv("API_KEY")
)

EMBED_MODEL = os.getenv("EMBED_MODEL")
KB_FOLDER = os.getenv("KB_FOLDER")


#Get the embedding of text from embedding model
def get_embedding(text):
    response =  client.embeddings.create(
        model=EMBED_MODEL,
        input=text,
    )
    return response.data[0].embedding


#Compute cosine similarity between two vectors
def cosine_similarity(A,B):
    dotProd=np.dot(A,B)
    normA=np.linalg.norm(A)
    normB=np.linalg.norm(B)
    return dotProd/(normA*normB)


#load documnets
def load_documents(folder=KB_FOLDER):
    documents = []

    for filename in sorted(os.listdir(folder)):
        if not filename.endswith(".txt"):
            continue

        path = os.path.join(folder, filename)
        with open(path, "r", encoding="utf-8") as f:
            documents.append(
                {
                    "source": filename,
                    "text": f.read()
                }
            )
    return documents


#Add embeddings to documents
def add_embeddings(documents):
    for document in documents:
        vector = get_embedding(document["text"])
        document["vector"] = vector

    return documents


#Search top_k documents based on user_query
def search(query, documents, top_k=3):
    query_vector = get_embedding(query)

    results = []
    for document in documents:
        score = cosine_similarity(query_vector, document["vector"])
        results.append(
            {
                "score": score,
                "source": document["source"],
                "text": document["text"],
                "size": len(document["text"])
            }
        )

    results.sort(key=lambda rec: rec["score"], reverse=True)
    return results[:top_k]



#testing method
def test(user_query,documents, top_k=3):
    print(f"\nUser Query: {user_query}\n")

    results = search(user_query, documents, top_k)

    for r in results:
        print(f"{r['score']:.2f} | {r['source']} | {r['size']} characters")



documents = load_documents()
documents = add_embeddings(documents)

print(f"We have embedded {len(documents)} documents")

user_query = "How many days I will get for maternity leave ?"
test(user_query, documents, top_k=3)