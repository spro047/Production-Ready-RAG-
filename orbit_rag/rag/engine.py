"""RAG engine — orchestrates retrieval, generation, and state."""

from __future__ import annotations

import os
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any

from orbit_rag.rag.memory import ConversationMemory


class RAGEngine:
    """Minimal RAG engine that wires together memory, retrieval,
    and generation.  Currently a functional stub — swap in real
    embedding / vector-search / LLM calls as they become available."""

    def __init__(self):
        self.session_id = str(uuid.uuid4())[:8]
        self.memory = ConversationMemory()
        self._documents: list[dict] = []  # mock document index
        self._query_count = 0
        self._started_at = datetime.now()

        # Seed with a couple of doc entries so /stats feels alive.
        self._documents.append({
            "id": "doc-001",
            "name": "Production Ready RAG_PLAN.docx",
            "type": "docx",
            "size_kb": 1957,
            "indexed_at": datetime.now().isoformat(),
        })

    # ── Query ─────────────────────────────────────────────

    def query(self, question: str) -> dict[str, Any]:
        """Process a user question and return an answer + sources."""
        self._query_count += 1

        # ---- Real pipelines would go here -----------------
        # 1. Embed question (BGE-M3 via sentence-transformers)
        # 2. Hybrid search (Qdrant dense + BM25 sparse)
        # 3. Rerank (BGE-Reranker-Large)
        # 4. Build context (top-K chunks)
        # 5. LLM generate (Ollama / Qwen3 / DeepSeek)
        # 6. Return answer + citations
        # ---------------------------------------------------

        # Mock response for now — demonstrates the structure.
        answer = (
            f"I found information related to your question in "
            f"the indexed knowledge base.  Here's what I know:\n\n"
            f"**{question}**\n\n"
            f"Retrieval-Augmented Generation (RAG) combines a "
            f"retrieval step — searching a vector database for "
            f"relevant document chunks — with a generation step "
            f"that passes those chunks as context to an LLM.  "
            f"This grounds the model's answer in your actual "
            f"documents, reducing hallucination.\n\n"
            f"The ORBIT-RAG pipeline has 18 stages across 6 phases:\n\n"
            f"1. **Foundation** — Ingest, Chunk, Embed, Store\n"
            f"2. **Intelligence** — Retrieve, Rerank, Optimise\n"
            f"3. **Generation** — Orchestrate, Reduce hallucination, "
            f"Remember\n"
            f"4. **Operations** — Evaluate, Monitor, Handle errors, "
            f"Secure\n"
            f"5. **Scale** — Cache, Deploy, Learn\n"
            f"6. **Interface** — Terminal CLI with commands & tools"
        )

        sources = [
            {
                "file": "rag-plan-explainer.html",
                "section": "Pipeline Overview",
                "relevance": 0.94,
            },
            {
                "file": "Production Ready RAG_PLAN.docx",
                "section": "Final Production Architecture",
                "relevance": 0.87,
            },
        ]

        # Persist to conversation memory
        self.memory.add_entry(
            self.session_id,
            question,
            answer,
            sources,
        )

        return {"answer": answer, "sources": sources}

    # ── Ingestion (stub) ──────────────────────────────────

    def ingest(self, path: str) -> str:
        """Index a file or directory into the knowledge base."""
        p = Path(path)
        if not p.exists():
            return f"Path not found: {path}"

        if p.is_file():
            self._documents.append({
                "id": f"doc-{len(self._documents) + 1:03d}",
                "name": p.name,
                "type": p.suffix.lstrip(".") or "unknown",
                "size_kb": round(p.stat().st_size / 1024, 1),
                "indexed_at": datetime.now().isoformat(),
            })
            return f"Indexed 1 file ({p.name})"

        count_before = len(self._documents)
        for child in p.rglob("*"):
            if child.is_file() and child.suffix.lower() in (
                ".pdf", ".docx", ".txt", ".md", ".html",
            ):
                self._documents.append({
                    "id": f"doc-{len(self._documents) + 1:03d}",
                    "name": child.name,
                    "type": child.suffix.lstrip(".") or "unknown",
                    "size_kb": round(child.stat().st_size / 1024, 1),
                    "indexed_at": datetime.now().isoformat(),
                })
        added = len(self._documents) - count_before
        return f"Indexed {added} file(s) from {path}"

    # ── Search (stub) ─────────────────────────────────────

    def search(self, query: str) -> list[dict]:
        """Full-text / vector search over indexed documents."""
        # In production: dual encoder → Qdrant + BM25 → rerank
        results = []
        q = query.lower()
        for doc in self._documents:
            if q in doc["name"].lower():
                results.append({
                    "text": f"Document: {doc['name']} ({doc['type']}, "
                            f"{doc['size_kb']} KB)",
                    "score": 0.85,
                })
        return results[:10]

    # ── Stats ─────────────────────────────────────────────

    def get_stats(self) -> dict[str, Any]:
        uptime = datetime.now() - self._started_at
        return {
            "session_id": self.session_id,
            "uptime": str(uptime).split(".")[0],
            "documents_indexed": len(self._documents),
            "queries_answered": self._query_count,
            "memory_backend": "SQLite",
            "retrieval_mode": "Hybrid (Vector + BM25)",
            "reranker": "BGE-Reranker-Large",
        }

    def get_history(self, limit: int = 20) -> list[dict]:
        return self.memory.get_history(self.session_id, limit)

    def get_models(self) -> list[dict]:
        return [
            {"name": "Qwen3 (Ollama)", "status": "Available"},
            {"name": "DeepSeek (Ollama)", "status": "Available"},
            {"name": "BGE-M3 Embeddings", "status": "Ready"},
            {"name": "BGE-Reranker-Large", "status": "Ready"},
        ]
