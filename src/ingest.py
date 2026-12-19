"""Ingest Seed To Tree blog content from the public API, with offline fallback."""
from __future__ import annotations
import json, urllib.request
from pathlib import Path
from rag import Document

API = "https://seedtotree-backend.vercel.app/api/blogs"
SAMPLE = Path(__file__).resolve().parent.parent / "data" / "sample_corpus.json"

def load_documents(api_url: str = API, timeout: int = 15) -> list[Document]:
    try:
        req = urllib.request.Request(api_url, headers={"User-Agent": "seedtotree-rag-assistant/1.0"})
        posts = json.load(urllib.request.urlopen(req, timeout=timeout))
        docs = []
        for p in posts:
            if not p.get("isPublished", True):
                continue
            text = " ".join(str(p.get(f, "")) for f in
                            ("title", "headline", "summary", "description", "category", "tags"))
            docs.append(Document(id=str(p.get("slug") or p.get("id")),
                title=p.get("title", "Untitled"),
                url=p.get("blogDetailLink") or p.get("mainEntityOfPage") or "https://seedtotree.netlify.app",
                text=text, category=p.get("category", ""), tags=str(p.get("tags", ""))))
        if docs:
            return docs
    except Exception:
        pass
    return [Document(**d) for d in json.loads(SAMPLE.read_text())]
