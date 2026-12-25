import retrieval as rt
import ingestion as ing
from langchain_ollama import ChatOllama, OllamaEmbeddings
from pydantic import BaseModel
from langgraph.types import interrupt, Command
from langgraph.graph import START, END, StateGraph 
from langgraph.checkpoint.memory import MemorySaver

llm = ChatOllama(model='qwen3:4b')

embeddings = OllamaEmbeddings(
    model="embeddinggemma:latest"
)

is_database = rt.check_database()
if not is_database:
    print("Database not found. Starting ingestion...")
    ing.ingestion()
else:
    print("Database connected!")

class graph_State(BaseModel):
    query: str = ''
    context: str = ''
    response: str = ''
    feedback: str = ''
    approval: str = ''

def embedding_query(state: graph_State):
    embedded_query = embeddings.embed_documents([state.query])
    results = rt.get_similar_chunks(embedded_query)
    context = "\n\n".join(results['documents'][0])
    return {'context' : context}

def llm_call(state: graph_State):
    response = llm.invoke(f"""
    Answer the question using the following context.

    Context:
    {state.context}

    Question:
    {state.query}
    """).content
    
    print("AI: ", response)
    return {'response' : response}

def approval(state: graph_State):
    answer = interrupt("Do You Like the Answer, Appprove in Y/N")
    return {
        'approval' : answer
    }


def approval_condition(state: graph_State):
    if state.approval.lower() == 'y':
        return 'approved'
    elif state.approval.lower() == 'n':
        return 'rejected'
    else:
        return 'invalid'

def get_feedback(state: graph_State):
    feedback = interrupt("What Whould You wanted to add in this more")
    return {
        'feedback' : feedback,
    }

def llm_feedback(state:graph_State):
    response = llm.invoke(f"""
        Update you answer based on the feedback and feedback context.
    
        Question:
        {state.query}
    
        Context:
        {state.context}
        
        Previous Answer:
        {state.response}

        Feedback: 
        {state.feedback}
    """).content

    print('AI: ' ,response)
    return {'response' : response}

def thanks(state: graph_State):
    print("Thanks for choosing me!")
    return {}


graph = StateGraph(graph_State)

graph.add_node('embedding', embedding_query)
graph.add_node('llm_call', llm_call)
graph.add_node('approval', approval)
graph.add_node('llm_feedback', llm_feedback)
graph.add_node('get_feedback', get_feedback)
graph.add_node('thank', thanks)


graph.add_edge(START, 'embedding')
graph.add_edge('embedding', 'llm_call')
graph.add_edge('llm_call', 'approval')
graph.add_conditional_edges('approval', approval_condition, {
    'approved' : 'thank',
    'rejected' : 'get_feedback',
    'invalid' : 'approval'
})
graph.add_edge('get_feedback', 'llm_feedback')
graph.add_edge('llm_feedback', 'approval')
graph.add_edge('thank', END)


checkpointer = MemorySaver()

final_graph = graph.compile(checkpointer = checkpointer)

config = {
    'configurable': {
        'thread_id': 'abc1'
    }
}

query= input("User: ")

res = final_graph.invoke({
                'query' : query
            },
        config= config)


while res.get("__interrupt__"):
    
    question = res["__interrupt__"][0].value
    print("AI:", question)
    ans = input("User: ")

    res = final_graph.invoke(Command(resume = ans), config)

