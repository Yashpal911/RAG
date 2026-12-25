import retrieval as rt
import ingestion as ing
from langchain_ollama import ChatOllama, OllamaEmbeddings

is_database = rt.check_database()

llm = ChatOllama(model='qwen3:4b')

embeddings = OllamaEmbeddings(
    model="embeddinggemma:latest"
)

if not is_database:
    print("Database not found. Starting ingestion...")
    ing.ingestion()
else:
    print("Database connected!")

query = ''

def chat(query):
    embedd_query = embeddings.embed_documents([query])
    results = rt.get_similar_chunks(embedd_query)
    return results



def llm_call(query, context):
    response = llm.invoke(f"""
    Answer the question using the following context.

    Context:
    {context}

    Question:
    {query}
    """)

    return response.content

while True:
    query = input('user: ')
    if query.lower() == 'end':
        break
    res = chat(query)
    context = "\n\n".join(res['documents'][0])

    ai = llm_call(query, context)

    print('AI: ', ai)
   