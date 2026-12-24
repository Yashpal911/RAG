import chromadb
import os

client = chromadb.PersistentClient(
    path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "chroma_db")
)

collection = client.get_or_create_collection(
    name="pdf_documents"
)
def create_database(embedded_chunks):
    chunk_index = 1

    for data in embedded_chunks:
        collection.upsert(
            ids=[str(chunk_index)],
            documents=[data['content']],
            embeddings=[data['embedding']],
            metadatas=[data['metadata']]
        )
        chunk_index += 1

    return "ChromaDB initialized"



