import chromadb
from sentence_transformers import SentenceTransformer
import os

# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Create Chroma client
client = chromadb.PersistentClient(path="./chroma_db")

# Create collection
collection = client.get_or_create_collection(
    name="sports_quiz"
)


def load_documents():
    """
    Load all text files from the data folder
    and store them in ChromaDB.
    """

    data_folder = "./data"

    ids = []
    documents = []
    embeddings = []

    index = 1

    for filename in os.listdir(data_folder):

        if filename.endswith(".txt"):

            filepath = os.path.join(data_folder, filename)

            with open(filepath, "r", encoding="utf-8") as file:
                text = file.read()

            chunks = text.split("\n")

            for chunk in chunks:

                chunk = chunk.strip()

                if chunk == "":
                    continue

                embedding = embedding_model.encode(chunk).tolist()

                ids.append(str(index))
                documents.append(chunk)
                embeddings.append(embedding)

                index += 1

    if len(ids) > 0:

        try:
            collection.add(
                ids=ids,
                documents=documents,
                embeddings=embeddings
            )
            print("Documents added successfully.")
        except Exception:
            print("Documents may already exist in ChromaDB.")


def search_documents(query, top_k=5):
    """
    Search the vector database.
    """

    query_embedding = embedding_model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results["documents"][0]