
from pypdf import PdfReader
import os
import tiktoken
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings


base_dir = os.path.dirname(os.path.abspath(__file__))
doc_dir = os.path.join(base_dir, 'documents')
files = os.listdir(doc_dir)

final = []

# PDF Extraction
for file in files:
    if file.lower().endswith('.pdf'):
        file_url = os.path.join(doc_dir, file)
        reader = PdfReader(file_url)
        full_text = ''

        for page in reader.pages:
            text = page.extract_text() or ""
            full_text += text + "\n"

        data = {
            'content': full_text,
            'source': file
        }
        final.append(data)

encoding = tiktoken.get_encoding('cl100k_base')

# Recursive Token-Based Chunking
splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
    encoding_name='cl100k_base',
    chunk_size=400,
    chunk_overlap=20,
    separators=["\n\n", "\n", " ", ""]
)

chunks = []

for data in final:
    text = data['content']
    source = data['source']

    split_chunks = splitter.split_text(text)

    for chunk_text in split_chunks:

        chunks.append({
            'content': chunk_text,
            'metadata': {
                'source': source,
            }
        })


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
