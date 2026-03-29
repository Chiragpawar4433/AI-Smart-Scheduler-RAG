import chromadb
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

chroma_client = chromadb.Client()

collection = chroma_client.get_or_create_collection(
    name="task_knowledge"
)


knowledge = [

"Morning hours are best for deep work tasks",

"Emails and communication tasks should be scheduled in afternoon",

"Breaks improve productivity after 90 minutes of work",

"Creative work should be scheduled when energy levels are highest",

"Heavy cognitive tasks should be completed before meetings",

"Meetings should be grouped together to reduce context switching",

"Administrative tasks should be scheduled during low energy periods"

]


def ingest():

    for i, text in enumerate(knowledge):

        embedding = embedding_model.encode(text).tolist()

        collection.add(
            ids=[str(i)],
            embeddings=[embedding],
            documents=[text]
        )


if __name__ == "__main__":
    ingest()