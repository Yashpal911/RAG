from pypdf import PdfReader
import os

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


print(content[1]['source'])        
