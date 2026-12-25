import chromadb
import os

client = chromadb.PersistentClient(
    path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "chroma_db")
)

def check_database():

    try:
        collection = client.get_collection(name="pdf_documents")

        if collection.count() > 0:
            return True

        return False

    except Exception:
        return False



def get_similar_chunks(query_vector):
    collection = client.get_collection(name="pdf_documents")
    results = collection.query(
        query_embeddings=query_vector,
        n_results=5
    )

    return results
    