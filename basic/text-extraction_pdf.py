from pypdf import PdfReader
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

doc_dir = os.path.join(base_dir, "documents", "Dourine Act.pdf")

reader = PdfReader(doc_dir)    

full_text = ""

for page in reader.pages:
    page_text = page.extract_text()

print(page_text)

# ForSingle Page Text Extraction
# page = reader.pages[4]

# text = page.extract_text()

# print(text)