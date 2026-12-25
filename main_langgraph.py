import retrieval as rt
import ingestion as ing
from langchain_ollama import ChatOllama, OllamaEmbeddings
from pydantic import BaseModel

is_database = rt.check_database()

llm = ChatOllama(model='qwen3:4b')

embeddings = OllamaEmbeddings(
    model="embeddinggemma:latest"
)

class graph_State(BaseModel):
    query: str = ''
    context: str = ''
    feedback: str = ''
    feedback_context: str = ''
    approved: bool = False
