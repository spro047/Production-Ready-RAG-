# AGENTS.md — PRODUCTION_RAG

## What this repo is

A single design/plan document for building a production-ready RAG (Retrieval-Augmented Generation) system. **No code lives here.** This is an architectural reference, not an implementation.

## Repo structure

- **`RAG_PLAN.md`** (~10k lines) — the whole plan. Covers data ingestion, chunking, embeddings, retrieval, reranking, evaluation, monitoring, and deployment. Has sections on chunking strategies, metadata extraction, incremental ingestion, queue-based processing, OCR pipelines, evaluation metrics (MRR, NDCG, Hit Rate, Faithfulness), and production security.
- **`.codegraph/`** — Auto-generated code analysis database (SQLite). Entire directory is gitignored. Never edit manually.

## No git repo

This directory is not tracked by git. There is no version control, no branches, no CI/CD, no commit history. Any changes are local.

## No build / test / lint tooling

There is no compiler, test runner, package manager, formatter, or type checker. Agents should not attempt to run any build or verification commands.

## No existing instruction files to merge

No `opencode.json`, `.cursorrules`, `.cursor/rules/`, `CLAUDE.md`, or similar guidance files exist. This `AGENTS.md` is the single instruction source.

## Shell commands (will not work)

- `npm`, `pip`, `cargo`, `go` — none of these apply
- `git` — not a git repo
- `pytest`, `cargo test`, `tsc`, `ruff`, `biome` — nothing to run

## Agent guidance

- Read `RAG_PLAN.md` for any RAG architecture question — it is the repo's sole artifact.
- If asked to implement from this plan, the repo itself has no scaffolding. Implementation would be a greenfield project.
- `.codegraph/` is a local analysis cache. If absent or empty, that is normal — it gets regenerated when a codegraph tool scans the plan.
- The plan is prose with code-block examples (Python snippets for chunking, embedding, evaluation). These are illustrative, not checked into the repo as runnable files.
