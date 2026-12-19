"""Retrieval evaluation: hit@3 on labelled questions. Run: python evaluate.py"""
import sys
sys.path.insert(0, "src")
from cli import build_index

CASES = [
    ("How can students apply to universities in Türkiye?", ["turkiye", "türkiye", "turkish", "istanbul", "admission"]),
    ("How do AI automation workflows work in a business?", ["automation", "workflow"]),
    ("What training and digital skills courses are available?", ["training", "course", "skills", "learn"]),
    ("Website development with React and Node", ["website", "react", "web", "software"]),
    ("Istanbul transport and student life", ["istanbul", "transport", "student"]),
]

if __name__ == "__main__":
    index = build_index(); hits = 0
    for question, keywords in CASES:
        top = index.search(question, k=3)
        ok = any(any(kw in (c.title + " " + c.text).lower() for kw in keywords) for c, _ in top)
        hits += ok
        print(f"{'PASS' if ok else 'MISS'}  {question}  ->  {[c.title[:60] for c, _ in top]}")
    print(f"\nHit@3: {hits}/{len(CASES)} = {hits/len(CASES):.0%}")
