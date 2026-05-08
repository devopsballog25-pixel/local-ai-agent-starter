# local-ai-agent-starter

A working local AI agent that answers questions about your documents. Zero API cost. Everything runs on your machine.

## What this uses

All four components independently verified at [repoverifier.dev](https://repoverifier.dev):

- [ollama](https://github.com/ollama/ollama) — Local LLM runner [![RepoVerifier: SOLID](https://repoverifier.dev/badges/solid.svg)](https://repoverifier.dev/reviews/ollama-ollama)
- [litellm](https://github.com/BerriAI/litellm) — LLM interface [![RepoVerifier: SOLID](https://repoverifier.dev/badges/solid.svg)](https://repoverifier.dev/reviews/berriai-litellm)
- [llama_index](https://github.com/run-llama/llama_index) — RAG pipeline [![RepoVerifier: SOLID](https://repoverifier.dev/badges/solid.svg)](https://repoverifier.dev/reviews/run-llama-llama_index)
- [chroma](https://github.com/chroma-core/chroma) — Vector store [![RepoVerifier: SOLID](https://repoverifier.dev/badges/solid.svg)](https://repoverifier.dev/reviews/chroma-core-chroma)

## Prerequisites

1. Python 3.10+
2. [Ollama](https://ollama.com) installed and running
3. llama3.2 model pulled:

```bash
ollama pull llama3.2
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

Ask a question about your documents:

```bash
python agent.py "How do I deploy to Railway?"
```

Re-index after adding new documents:

```bash
python agent.py --ingest
```

Or run ingestion separately:

```bash
python ingest.py
```

## Add your own documents

Drop any `.md`, `.txt`, or `.pdf` files into the `/docs` folder and run:

```bash
python agent.py --ingest
```

## How it works

1. Documents in `/docs` are chunked by llama_index
2. Chunks are embedded and stored in chroma (`./data/chroma`)
3. Your question is embedded and matched against stored chunks
4. Relevant chunks are passed to ollama via litellm
5. ollama generates an answer using only your documents

```
/docs/*.md  →  llama_index (chunk + embed)  →  chroma (store)
                                                    ↓
question  →  chroma (retrieve)  →  litellm  →  ollama  →  answer
```

## Configuration

Copy `.env.example` to `.env` to override defaults:

```bash
cp .env.example .env
```

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server URL |
| `OLLAMA_MODEL` | `llama3.2` | Model to use |
| `CHROMA_PATH` | `./data/chroma` | Persistent vector store path |
| `DOCS_PATH` | `./docs` | Documents directory |

## Verified by

Built as the proof demo for the [Local Zero-Cost AI Agent Stack](https://repoverifier.dev/solutions/local-zero-cost-ai-agent) at repoverifier.dev.
