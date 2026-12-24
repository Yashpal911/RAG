from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunking(final):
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
            
    return chunks
