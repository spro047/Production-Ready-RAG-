# AGENTS.md — PRODUCTION_RAG

Architectural reference for a production RAG system. **No code, no build tooling, no git.**

## Repo files

| File | Purpose |
|---|---|
| `Production Ready RAG_PLAN.docx` (~2 MB) | Sole architectural plan — data ingestion, chunking, embeddings, retrieval, reranking, evaluation, monitoring, deployment. Prose with illustrative Python snippets. |
| `rag-plan-explainer.html` (~41 KB) | Text-searchable HTML version of the plan. Prefer this over the .docx when searching or extracting text. |
| `.codegraph/` | Auto-generated analysis cache (SQLite). Fully gitignored. Never edit. Regenerated when codegraph tools scan. |
| `.omo/run-continuation/` | OpenCode session state. Ignore during normal work. |

## Key facts

- **No code in this repo.** No scaffolding, no tests, no package manager. `npm`/`pip`/`cargo`/`pytest`/`tsc`/`git` will not do anything useful.
- **No opencode.json** or other instruction files exist. This is the single instruction source.
- **The .docx cannot be read with `read`.** Use `look_at` or extract via PowerShell (unzip → `document.xml`, extract `<w:t>` elements), or use `rag-plan-explainer.html` instead.
- **Greenfield if asked to implement.** This repo provides architecture guidance only — implementation starts from zero.
- Plan covers: chunking strategies, metadata extraction, incremental ingestion, queue-based processing, OCR pipelines, evaluation metrics (MRR, NDCG, Hit Rate, Faithfulness), production security.
