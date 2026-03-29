#User → UI (Streamlit) → FastAPI → RAG Pipeline → LLM (Ollama)
#                                      ↓
#                              ChromaDB + BM25 + Reranker


from fastapi import FastAPI
from pydantic import BaseModel

from main import rag_query

app = FastAPI()
#Creates backend server

class QueryRequest(BaseModel):
    #Defines input JSON:
    query: str


#/ask endpoint
#👉 When user sends request:
#calls your RAG system
#returns answer + sources

@app.post("/ask")
async def ask_question(request: QueryRequest):
    #we use async func coz Your API is blocking (one request at a time)
    # Handles multiple users
    # Non-blocking requests.
    answer, docs = rag_query(request.query)

    sources = [doc.page_content for doc in docs] if docs else []

    return {
        "question": request.query,
        "answer": answer,
        "sources": sources
    }

from fastapi.responses import StreamingResponse

def stream_response(query):
    def generate():
        answer, _ = rag_query(query)
        for word in answer.split():
            yield word + " "

    return generate()
class QueryRequest(BaseModel):
    query: str
    user_id: str

@app.post("/stream")
async def stream(request: QueryRequest):
    return StreamingResponse(stream_response(request.query))

#the above function  is used to Send response token by token which is called straming

#Run backend:-     uvicorn app.api:app --reload
#open: http://127.0.0.1:8000/docs

from prometheus_client import Counter

REQUEST_COUNT = Counter("requests_total", "Total Requests")

@app.get("/ask")
def ask():
    REQUEST_COUNT.inc()