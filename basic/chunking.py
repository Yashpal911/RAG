from pypdf import PdfReader
import os
import sys
import tiktoken

base_url = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

doc_path = os.path.join(base_url, 'documents', 'Dourine Act.pdf')

if not os.path.exists(doc_path):
    print("File does not exist")
    sys.exit()

reader = PdfReader(doc_path)
final_text = ''

for page in reader.pages:
    text = page.extract_text()
    final_text += text

#char chunking
chunk = []
chunk_size = 400
start = 0
end = 0
overlap = 20


# while start < len(final_text):
#     end = start + chunk_size
#     chunk_data = final_text[start:end]
#     chunk.append(chunk_data)
#     start = end - overlap 


# print(f"\nTotal chunks: {len(chunk)}")



#token chunking
encoding = tiktoken.get_encoding("cl100k_base")
tokens = encoding.encode(final_text)

while start < len(tokens):
    end = start + chunk_size
    chunk_data = tokens[start:end]
    chunk.append(chunk_data)
    start = end - overlap 


for token_chunk in chunk:
    decoded_text = encoding.decode(token_chunk)
    print(decoded_text)
    print('----'*20)
    print('----'*20)