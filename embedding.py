from recurssive_chunking import chunks
from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="embeddinggemma:latest"
)

all_texts = []

for chunk in chunks:
    all_texts.append(chunk['content'])

vectors = embeddings.embed_documents(all_texts)

embedded_chunks = []

for chunk, vector in zip(chunks, vectors):
    embedded_chunks.append({
        'content': chunk['content'],
        'metadata': chunk['metadata'],
        'embedding': vector
    })
