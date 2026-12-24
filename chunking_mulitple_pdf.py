from pypdf import PdfReader
import os
import tiktoken

base_dir = os.path.dirname(os.path.abspath(__file__))
doc_dir = os.path.join(base_dir, 'documents')
files = os.listdir(doc_dir)


content = []

for file in files:
    if file.lower().endswith(".pdf"):
        pdf_path = os.path.join(doc_dir, file)
        reader = PdfReader(pdf_path)
        full_text = ''
        for page in reader.pages:
            page_text = page.extract_text()
            full_text += page_text
        file_data = {
            'source' : file,
            'content' : full_text,
            'pages' : len(reader.pages)
        }

        content.append(file_data)




#Chunking
chunk = []
chunk_size = 400
chunk_overlap = 20
encoding = tiktoken.get_encoding('cl100k_base')


for document in content:
    text = document['content']
    source = document['source']
    chunk_number = 0
    start = 0
    end = 0
    tokens = encoding.encode(text)
    while start < len(tokens):
        end = start + chunk_size
        chunked = tokens[start:end]
            
        chunk_data = {
            'content' : encoding.decode(chunked),
            'metadata' : {
                'source':  source,
                'chunk' : chunk_number
            },
        }
        chunk_number += 1
        chunk.append(chunk_data)
        start = end - chunk_overlap
            
print(chunk[1]['metadata']['source'])