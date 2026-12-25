import chromadb
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

EMBED_MODEL=os.getenv("EMBED_MODEL")


def get_embedding(text):
    response=client.embeddings.create(
        model=EMBED_MODEL,
        input=text
    )
    return response.data[0].embedding


chunks={
    "c0":"Leave Policy - Maternity and Paternity Leave\nMaternity leave is 26 weeks of paid leave. Paternity leave is 10 working days and must be taken within 3 months of the child's birth.",
    "c1":"Medical Policy - Maternity Cover\nHospitalization for childbirth is covered up to 75,000 rupees. The maternity cover starts after 9 months of service.",
    "c2":"Travel Expense - Reimbursement\nSubmit expense claims within 30 days of the trip with all receipts attached. Approved claims are reimbursed within 7 working days.",
    "c3":"Tech Docs - Deployment Windows\nProduction deployments are allowed on Tuesdays and Thursdays between 11 AM and 4 PM. There are no deployments on Fridays."
}

ids=list(chunks.keys())
documents=list(chunks.values())


embeddings=[]
for s in documents:
    embedding=get_embedding(s)
    embeddings.append(embedding)



# chroma = chromadb.Client()
chroma = chromadb.PersistentClient(path="./chromadmStorage")

safeclick_collection = chroma.get_or_create_collection(
    name="safeclick",
    configuration={
        "hnsw" : {
            "space" : "cosine"
        }
    }
)


safeclick_collection.upsert(
    ids=ids,
    documents=documents,
    embeddings=embeddings,
)

query="When is the production deployment allowed ?"
query_embedding=get_embedding(query)

results=safeclick_collection.query(
    query_embeddings=[query_embedding],
    n_results=1
)



# results = safeclick_collection.query(
#     query_texts=["When is the production deployment allowed"],
#     n_results=1
# )

print(results["documents"][0])
