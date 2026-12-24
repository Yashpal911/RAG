from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="embeddinggemma:latest",
    dimensions=3,
)

def generate_embeddings(chunks):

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
        
    return embedded_chunks
