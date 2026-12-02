import os 
from langchain_text_splitters import CharacterTextSplitter , RecursiveCharacterTextSplitter 
from langchain_core.documents import Document

current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, 'documents', 'laptop.txt')


# Load text using Python
with open(file_path, 'r') as file:
    text = file.read()

# Convert into LangChain Document
documents = [
    Document(
        page_content=text,
        metadata={"source": file_path}
    )
]

text_splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 50)

# text_splitter = CharacterTextSplitter(chunk_size = 1000, chunk_overlap = 0)
docs = text_splitter.split_documents(documents)

for i, doc in enumerate(docs):
    print(f"\nChunk {i + 1}")
    print("Content:", doc.page_content)