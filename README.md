# Seed To Tree RAG Assistant

**Retrieval-Augmented Generation (RAG) assistant over [Seed To Tree Academy](https://seedtotree.netlify.app) blog content** — chunking, TF-IDF embeddings/vector search, citation-grounded answer generation, and optional LLM generation (Google Gemini / OpenAI). Built by [Hamza Khalid Bhutta](https://www.linkedin.com/in/hamza-khalid-bhutta/), M.Sc. AI researcher and Founder of Seed To Tree Academy.

> Runs with **zero dependencies and no API key** for the demo. Add `GEMINI_API_KEY` or `OPENAI_API_KEY` to switch from extractive answers to LLM-generated, citation-grounded answers.

## Business problem & niche

Seed To Tree Academy advises students (especially from Pakistan) on studying in Türkiye: admissions, documents, scholarships, residence permits, and student life/transport in Istanbul. Those answers already exist across 38 Academy blog posts, but students still ask the same questions one-by-one. This assistant turns that content into a **citation-grounded student Q&A service** that can sit on the Academy site, answer instantly with sources, and route complex cases to human consultancy — AI workflow automation for EdTech.

Example questions it answers from Academy content: *How do I apply to Turkish universities? What documents are needed? What scholarships exist? How does Istanbul student transport work?*

## Skills demonstrated (AI/GenAI roles)

RAG architecture · document ingestion & chunking · embeddings/vector search · prompt engineering for grounded generation · LLM provider integration (Gemini/OpenAI) · citation/faithfulness design · retrieval evaluation · Python APIs

## Architecture

```mermaid
flowchart LR
    A[Seed To Tree public blog API<br/>38 posts] --> B[Ingestion<br/>src/ingest.py]
    B --> C[Chunking<br/>700 chars, 120 overlap]
    C --> D[TF-IDF embeddings<br/>cosine vector search]
    Q[User question] --> D
    D --> E[Top-k retrieved chunks<br/>best chunk per document]
    E --> F{LLM key set?}
    F -->|GEMINI_API_KEY / OPENAI_API_KEY| G[LLM generation<br/>grounded prompt + citations]
    F -->|no key| H[Extractive fallback<br/>cited sentences]
    G --> I[Answer + citations]
    H --> I
```

## Features

- **Live ingestion** from the public Seed To Tree blog API, with an offline sample corpus fallback
- **Chunking** with sentence-aware boundaries and overlap
- **Vector search** over sparse TF-IDF embeddings (dependency-light; clean swap-in point for dense embeddings such as sentence-transformers or Gemini embeddings)
- **Prompt engineering** for grounded generation: answer only from sources, cite every claim, admit when sources don't cover the question
- **LLM providers**: Google Gemini or OpenAI via environment variables; graceful extractive fallback
- **CLI + optional FastAPI** `/ask` endpoint
- **Retrieval evaluation** script and unit tests

## Quickstart

```bash
cd src
python cli.py "How can students apply to universities in Türkiye and what documents are needed?"
```

Optional LLM generation:

```bash
export GEMINI_API_KEY="your-key"      # or OPENAI_API_KEY
python cli.py "How do AI automation workflows work?"
```

Optional API server:

```bash
pip install -r requirements-optional.txt
cd src && uvicorn app:app --reload   # POST /ask {"question": "..."}
```

## Evaluation (real run, 19 Dec 2026)

- Corpus: **38 live blog posts → 124 chunks** indexed from the public API
- Retrieval **Hit@3: 5/5 (100%)** on labelled questions covering Turkish admissions, AI automation, training, web development, and Istanbul student life (`python evaluate.py`)
- Unit tests: **4/4 passing** (`python -m unittest discover -s tests`)

Small labelled set — treat Hit@3 as a smoke test, not a benchmark. Next steps: dense embeddings, reranking, larger eval set with answer-faithfulness scoring.

## Tech stack

Python · RAG · LLM · Generative AI · embeddings · vector search · TF-IDF · prompt engineering · Google Gemini API · OpenAI API · FastAPI

## Environment variables

| Variable | Purpose |
|---|---|
| `GEMINI_API_KEY` | Enable Gemini generation (optional) |
| `GEMINI_MODEL` | Default `gemini-2.0-flash` |
| `OPENAI_API_KEY` | Enable OpenAI generation (optional) |
| `OPENAI_MODEL` | Default `gpt-4o-mini` |

No secrets are stored in this repository.
