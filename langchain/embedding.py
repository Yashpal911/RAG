import os
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_chroma import Chroma

current_dir = os.path.dirname(os.path.abspath(__file__))
file_dir = os.path.join(current_dir, 'documents', 'laptop.txt')
db_dir = os.path.join(current_dir, 'db', 'chroma_db')


if not os.path.exists(db_dir):

    if not os.path.exists(file_dir):
        print('File Not Exist')
        exit() 

    with open(file_dir, 'r', encoding='utf-8') as file:
        text = file.read()

    documents=[
        Document(
            page_content= text,
            metadata = {'source' : file_dir}
        ) 
    ]

    text_split = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 50)

    chunks = text_split.split_documents(documents)


    # selecting model
    embeddings = OllamaEmbeddings(model='embeddinggemma')


    # embedding has been done with chroma_db
    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=db_dir
    )
