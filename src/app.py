"""Optional FastAPI UI/API. Run: pip install fastapi uvicorn && uvicorn app:app --reload (from src/)"""
try:
    from fastapi import FastAPI
    from pydantic import BaseModel
except ImportError as exc:  # keep core demo dependency-free
    raise SystemExit("Install optional deps: pip install -r requirements-optional.txt") from exc
from cli import build_index
from rag import answer

app = FastAPI(title="Seed To Tree RAG Assistant")
INDEX = build_index()

class Query(BaseModel):
    question: str
    k: int = 4

@app.get("/health")
def health():
    return {"status": "ok", "chunks": len(INDEX.chunks)}

@app.post("/ask")
def ask(q: Query):
    return answer(q.question, INDEX, q.k)
