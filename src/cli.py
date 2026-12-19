"""CLI: python -m cli "How do I apply to a Turkish university?" (run from src/)"""
import sys
from ingest import load_documents
from rag import TfidfIndex, answer, chunk_document

def build_index() -> TfidfIndex:
    docs = load_documents()
    chunks = [c for d in docs for c in chunk_document(d)]
    print(f"Indexed {len(docs)} documents / {len(chunks)} chunks", file=sys.stderr)
    return TfidfIndex(chunks)

if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "What does Seed To Tree Academy do?"
    result = answer(question, build_index())
    print(f"\n{result['answer']}\n\nMode: {result['mode']}")
    for c in result["citations"]:
        print(f"[{c['n']}] {c['title']} — {c['url']} (score {c['score']})")
