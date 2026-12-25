import text_extraction as tx
import chunking as chnk
import embedding as em
import database as db

def ingestion():
    print('Started Extraction from documents')
    content = tx.get_files()
    print('Data Extracted')

    print('Started Chunking')
    chunks = chnk.chunking(content)
    print('Chunking Completed')

    print('Started Embedding Generation')
    embedded = em.generate_embeddings(chunks)
    print('Embeddings Generated')

    print('Initializing ChromaDB')
    data_base = db.create_database(embedded)
    print('ChromaDB Initialized')
