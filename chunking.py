from pypdf import PdfReader
import os
import sys

base_url = os.path.dirname(os.path.abspath(__file__))

doc_path = os.path.join(base_url, 'documents', 'Dourine Act.pdf')

if not os.path.exists(doc_path):
    print("File does not exist")
    sys.exit()

reader = PdfReader(doc_path)
final_text = ''

for page in reader.pages:
    text = page.extract_text()
    final_text += text

#chunking
chunk = []
chunk_size = 400
start = 0
end = 0
overlap = 20


while start < len(final_text):
    end = start + chunk_size
    chunk_data = final_text[start:end]
    chunk.append(chunk_data)
    start = end - overlap 


print(f"\nTotal chunks: {len(chunk)}")
