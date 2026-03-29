import chromadb
from sentence_transformers import SentenceTransformer

# load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# connect to vector DB
chroma_client = chromadb.Client()

collection = chroma_client.get_or_create_collection(
    name="task_knowledge"
)


def retrieve_context(query, top_k=3):
    """
    Retrieves relevant context from vector database
    """

    query_embedding = embedding_model.encode(query).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

    if results["documents"]:
        return results["documents"][0]

    return []


#---------------------new 
# from modules.rag.embeddings import get_embedding
# from modules.rag.vector_store import get_collection


# def retrieve_context(query, top_k=3):

#     collection = get_collection()

#     query_embedding = get_embedding(query)

#     results = collection.query(
#         query_embeddings=[query_embedding],
#         n_results=top_k
#     )

#     if results["documents"]:
#         return results["documents"][0]

#     return []