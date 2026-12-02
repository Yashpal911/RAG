import os 
from langchain_text_splitters import CharacterTextSplitter , RecursiveCharacterTextSplitter 
from langchain_core.documents import Document
from langchain_community.document_loaders import TextLoader

current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, 'documents', 'laptop.txt')

loader = TextLoader(file_path)



# Load text using Python
with open(file_path, 'r', encoding='utf-8') as file:
    text = file.read()

# Convert into LangChain Document
document = [
    Document(
        page_content=text,
        metadata={"source": file_path}
    )
]





text_splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 0)

# text_splitter = CharacterTextSplitter(chunk_size = 1000, chunk_overlap = 0)
docs = text_splitter.split_documents(document)

print(len(docs))
    