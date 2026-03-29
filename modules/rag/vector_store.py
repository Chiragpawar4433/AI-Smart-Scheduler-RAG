import chromadb
from modules.rag.embeddings import get_embedding

client = chromadb.Client()

collection = client.create_collection("scheduler")

def store_document(text):

    embedding = get_embedding(text)

    collection.add(
        documents=[text],
        embeddings=[embedding],
        ids=[str(hash(text))]
    )

def retrieve_documents(query):

    emb = get_embedding(query)

    results = collection.query(
        query_embeddings=[emb],
        n_results=5
    )

    return results["documents"]