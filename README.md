# AI-Powered Customer Support Agent

Customer support agent built with **Python, LangChain, RAG, ChromaDB, FastAPI and OpenRouter**.

> Security first: never commit or paste a real `.env` file or API key. If a key was shared anywhere, revoke/rotate it in OpenRouter and put only the new key in your local `.env`.

## What works

- Support workflow: classify intent -> retrieve -> rerank -> grade -> generate -> verify -> answer or human handoff, with LangChain for RAG retrieval and LLM calls
- RAG over `data/knowledge_base/` (sample FAQ included so the demo runs immediately)
- ChromaDB ingestion script for PDF/TXT knowledge-base files
- OpenRouter LLM answer generation when `OPENROUTER_API_KEY` is set
- Deterministic extractive fallback when no key is set, so the demo and tests still run
- FastAPI chat and upload endpoints
- PII redaction, ticket/customer services, conversation memory, evaluation helpers
- Unit tests that run with the standard library only

## Setup

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -e .
copy .env.example .env   # Windows
# cp .env.example .env   # macOS/Linux
```

Put your **new** OpenRouter key in `.env`:

```env
OPENROUTER_API_KEY=your_new_key_here
OPENROUTER_MODEL=openai/gpt-4o-mini
```

## Run

```bash
uvicorn support_agent.main:app --reload
```

Open http://127.0.0.1:8000/docs

Example request:

```bash
curl -X POST http://127.0.0.1:8000/chat/ask ^
  -H "Content-Type: application/json" ^
  -d "{\"customer_id\":\"cust-1\",\"message\":\"What is the return policy?\"}"
```

## Ingest documents into ChromaDB

Add PDF/TXT files to `data/knowledge_base/`, then:

```bash
python scripts/ingest_knowledge_base.py
python scripts/evaluate_rag.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Docker

```bash
docker compose up --build
```

## Project structure

```text
customer-support-agent/
|-- configs/
|-- data/knowledge_base/     sample FAQ + your PDFs
|-- data/sample/             evaluation questions
|-- scripts/                 ingest / evaluate / clear vector store
|-- src/support_agent/
|   |-- api/                 FastAPI routes and schemas
|   |-- graph/               workflow state, routing, nodes, builder
|   |-- rag/                 chunking, embeddings, vector store, retriever, reranker
|   |-- memory/              checkpointer + per-customer history
|   |-- services/            LLM, ticket and customer services
|   |-- evaluation/          metrics + optional RAGAS evaluation
|   |-- security/            authentication, access control, PII redaction
|   `-- observability/       logging and tracing
|-- tests/
|-- Dockerfile
|-- docker-compose.yml
|-- pyproject.toml
`-- requirements.txt
```

## Honest limitations

- Ticket/customer storage is in-memory; use a real database for production.
- Authentication helpers are included but not enforced on the demo endpoints.
- RAGAS evaluation is optional and needs the evaluation dependencies plus an LLM key.
- Without an API key, answers are extractive (taken from retrieved text), not LLM-generated.

## Author

**Shaik Mahmmad Siraz** - AI/ML Engineer | Python | Machine Learning | Generative AI | RAG | LangChain
