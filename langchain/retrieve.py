import os

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

current_dir = os.path.dirname(os.path.abspath(__file__))
db_dir = os.path.join(current_dir, 'db', 'chroma_db')

embeddings = OllamaEmbeddings(model='embeddinggemma')

query = "How to remove Laptop Keyboard"

# Load existing ChromaDB
db = Chroma(
    persist_directory=db_dir,
    embedding_function=embeddings
)

# results = db.similarity_search(
#     query,
#     k=3
# )

chunk = db.as_retriever(
    search_type="similarity",
    search_kwargs={
        "k": 5,
        # "score_threshold": 0.3
    }
)

results = chunk.invoke(query)

for i, doc in enumerate(results):
    print(f"\nResult {i + 1}")
    print("Content:", doc.page_content)