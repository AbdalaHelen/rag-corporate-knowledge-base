"""Camada de ferramenta sobre o retriever existente.

Esta ferramenta não cria índice, embeddings ou coleção. Ela somente normaliza a
saída de ``app.retrieval.retrieval.search`` para que as arquiteturas C2 e C3
possam registrar e acumular os documentos recuperados.
"""

from __future__ import annotations

import time
from typing import Any, Callable

from app.retrieval.retrieval import search


class RAGTool:
    """Ferramenta RAG que reutiliza exatamente o mecanismo de C1."""

    def __init__(
        self,
        top_k: int = 3,
        search_fn: Callable[..., dict[str, Any]] = search,
    ) -> None:
        self.top_k = top_k
        self._search_fn = search_fn

    def __call__(self, query: str) -> dict[str, Any]:
        start = time.perf_counter()
        result = self._search_fn(query, top_k=self.top_k)
        latency = time.perf_counter() - start

        raw_documents = (result.get("documents") or [[]])[0] or []
        raw_metadatas = (result.get("metadatas") or [[]])[0] or []
        raw_ids = (result.get("ids") or [[]])[0] or []

        documents = []
        for index, content in enumerate(raw_documents):
            metadata = (
                raw_metadatas[index]
                if index < len(raw_metadatas) and raw_metadatas[index]
                else {}
            )
            document_id = metadata.get(
                "document_id",
                raw_ids[index] if index < len(raw_ids) else f"result-{index + 1}",
            )
            documents.append(
                {
                    "document_id": str(document_id),
                    "content": str(content),
                    "metadata": metadata,
                }
            )

        return {
            "query": query,
            "documents": documents,
            "document_count": len(documents),
            "latency": latency,
        }
