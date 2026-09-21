"""Corrige somente Context Precision e Context Recall do RAGAS de C1.

Os contexts são reconstruídos por correspondência literal com os chunks já
persistidos no ChromaDB. Este script nunca chama ``collection.query`` e nunca
gera respostas, embeddings ou recuperações novas.
"""

from __future__ import annotations

import csv
import json
import os
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from statistics import fmean
from typing import Any

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "evaluation"

# Os caminhos informados na solicitação não existem neste ambiente. Mantemos
# compatibilidade com eles caso sejam disponibilizados, usando os arquivos
# oficiais efetivamente presentes no projeto como fallback.
REQUESTED_C1_RESULTS = Path("/home/rag-corporate-knowledge-base/golden_dataset_results_c1(1).csv")
REQUESTED_RAGAS_RESULTS = Path("/home/rag-corporate-knowledge-base/golden_dataset_ragas_c1.csv")
C1_RESULTS_FILE = REQUESTED_C1_RESULTS if REQUESTED_C1_RESULTS.exists() else DATA_DIR / "golden_dataset_results_c1.csv"
RAGAS_RESULTS_FILE = REQUESTED_RAGAS_RESULTS if REQUESTED_RAGAS_RESULTS.exists() else DATA_DIR / "golden_dataset_ragas_c1.csv"
OUTPUT_FILE = DATA_DIR / "golden_dataset_ragas_c1_v2.csv"
REPORT_FILE = DATA_DIR / "golden_dataset_ragas_c1_v2_report.md"

OPENAI_MODEL = "gpt-5-nano"
EMBEDDING_MODEL = "gemini-embedding-001"
RAGAS_VERSION = "0.4.3"
VALIDATION_IDS = ("Q001", "Q041", "Q096", "Q005")
MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 10


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    document_id: str
    content: str


def read_final_rows(path: Path) -> dict[str, dict[str, str]]:
    """Aplica a mesma regra do avaliador original: a última linha por ID vence."""
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        return {row["id"]: row for row in rows if row.get("id")}


def load_chunks() -> list[Chunk]:
    """Lê o índice persistido; propositalmente não faz consulta vetorial."""
    try:
        import chromadb
    except ModuleNotFoundError:
        # O ambiente dedicado ao RAGAS não instala ChromaDB; reutilizamos o
        # pacote já presente no ambiente principal somente para leitura local.
        chroma_site_packages = PROJECT_ROOT / ".venv" / "lib" / "python3.12" / "site-packages"
        if not chroma_site_packages.exists():
            raise
        sys.path.append(str(chroma_site_packages))
        import chromadb

    client = chromadb.PersistentClient(path=str(PROJECT_ROOT / "chroma_db"))
    collection = client.get_collection("helm_tech_knowledge_base")
    data = collection.get(include=["documents", "metadatas"])
    return [
        Chunk(
            chunk_id=str(data["ids"][index]),
            document_id=str(data["metadatas"][index]["document_id"]),
            content=str(data["documents"][index]),
        )
        for index in range(len(data["ids"]))
    ]


def reconstruct_contexts(row: dict[str, str], chunks: list[Chunk]) -> list[Chunk]:
    """Particiona exatamente o texto que C1 criou com ``'\\n\\n'.join(...)``.

    A solução precisa ser única e conter de um a três chunks, pois C1 usou
    ``top_k=3``. Caso não seja possível provar essa reconstrução, o script para.
    """
    context = row["retrieved_context"]
    source_ids = {source.strip() for source in row["top3_documents"].split(",") if source.strip()}
    candidates = [chunk for chunk in chunks if chunk.document_id in source_ids]
    memo: dict[int, list[list[Chunk]]] = {}

    def walk(position: int) -> list[list[Chunk]]:
        if position == len(context):
            return [[]]
        if position in memo:
            return memo[position]

        solutions: list[list[Chunk]] = []
        for chunk in candidates:
            if not context.startswith(chunk.content, position):
                continue
            end = position + len(chunk.content)
            if end == len(context):
                tails = [[]]
            elif context.startswith("\n\n", end):
                tails = walk(end + 2)
            else:
                tails = []
            solutions.extend([[chunk, *tail] for tail in tails])
        memo[position] = solutions
        return solutions

    solutions = walk(0)
    if len(solutions) != 1 or not 1 <= len(solutions[0]) <= 3:
        raise RuntimeError(
            f"{row['id']}: reconstrução não é exata; soluções={len(solutions)}, "
            f"chunks={len(solutions[0]) if len(solutions) == 1 else 'indeterminado'}"
        )
    return solutions[0]


def build_metrics() -> tuple[Any, Any]:
    """Usa as chamadas diretas de métricas compatíveis com RAGAS 0.4.3."""
    from google import genai
    from openai import AsyncOpenAI
    from ragas.embeddings import GoogleEmbeddings
    from ragas.llms import llm_factory
    from ragas.metrics.collections import ContextPrecision, ContextRecall

    load_dotenv()
    openai_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    google_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    evaluator_llm = llm_factory(OPENAI_MODEL, client=openai_client, max_tokens=8192)
    # Mantido para documentar a mesma configuração do avaliador original.
    # Context Precision/Recall nesta versão usam o LLM diretamente.
    _embedding = GoogleEmbeddings(client=google_client, model=EMBEDDING_MODEL)
    return ContextPrecision(llm=evaluator_llm), ContextRecall(llm=evaluator_llm)


def score_metric(metric: Any, *, question: str, contexts: list[str], reference: str) -> float | None:
    last_error: Exception | None = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            result = metric.score(
                user_input=question,
                retrieved_contexts=contexts,
                reference=reference,
            )
            value = getattr(result, "value", None)
            return float(value) if value is not None else None
        except Exception as error:
            last_error = error
            print(f"  tentativa {attempt}/{MAX_RETRIES} falhou: {type(error).__name__}: {error}")
            if attempt < MAX_RETRIES:
                time.sleep(RETRY_DELAY_SECONDS)
    assert last_error is not None
    raise last_error


def score_row(row: dict[str, str], reconstructed: list[Chunk], precision_metric: Any, recall_metric: Any) -> tuple[float | None, float | None]:
    contexts = [chunk.content for chunk in reconstructed]
    common = {
        "question": row["question"],
        "contexts": contexts,
        "reference": row["expected_answer"],
    }
    return (
        score_metric(precision_metric, **common),
        score_metric(recall_metric, **common),
    )


def save_csv(path: Path, rows: list[dict[str, str]]) -> None:
    fieldnames = list(rows[0].keys())
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def number(value: str | None) -> float | None:
    try:
        return float(value) if value not in (None, "") else None
    except ValueError:
        return None


def main() -> None:
    print("=" * 70)
    print("CORREÇÃO RAGAS C1 — CONTEXT PRECISION / CONTEXT RECALL")
    print("=" * 70)
    print(f"C1: {C1_RESULTS_FILE}")
    print(f"RAGAS original: {RAGAS_RESULTS_FILE}")

    c1_rows = read_final_rows(C1_RESULTS_FILE)
    original_rows = read_final_rows(RAGAS_RESULTS_FILE)
    if len(c1_rows) != 100 or len(original_rows) != 100:
        raise RuntimeError(f"Esperadas 100 questões únicas; C1={len(c1_rows)}, RAGAS={len(original_rows)}")
    if set(c1_rows) != set(original_rows):
        raise RuntimeError("IDs de C1 e da avaliação RAGAS não correspondem exatamente.")

    chunks = load_chunks()
    reconstructed = {question_id: reconstruct_contexts(row, chunks) for question_id, row in c1_rows.items()}
    print(f"Reconstrução literal validada para {len(reconstructed)} questões; nenhum retrieval executado.")

    precision_metric, recall_metric = build_metrics()
    corrected: dict[str, dict[str, str]] = {question_id: dict(row) for question_id, row in original_rows.items()}
    completed_ids: set[str] = set()
    if OUTPUT_FILE.exists():
        previous_v2 = read_final_rows(OUTPUT_FILE)
        for question_id, row in previous_v2.items():
            if question_id in corrected and row.get("context_precision", "") and row.get("context_recall", ""):
                corrected[question_id]["context_precision"] = row["context_precision"]
                corrected[question_id]["context_recall"] = row["context_recall"]
                completed_ids.add(question_id)
        print(f"Resultados v2 retomáveis encontrados: {len(completed_ids)}")

    print("\nVALIDAÇÃO PRÉVIA")
    for question_id in VALIDATION_IDS:
        row = original_rows[question_id]
        rebuilt = reconstructed[question_id]
        if question_id not in completed_ids:
            precision, recall = score_row(row, rebuilt, precision_metric, recall_metric)
            corrected[question_id]["context_precision"] = "" if precision is None else str(precision)
            corrected[question_id]["context_recall"] = "" if recall is None else str(recall)
            completed_ids.add(question_id)
            save_csv(OUTPUT_FILE, [corrected[key] for key in c1_rows if key in completed_ids])
        else:
            precision = number(corrected[question_id]["context_precision"])
            recall = number(corrected[question_id]["context_recall"])
        print(f"\nID: {question_id}")
        print(f"top3_documents: {row['top3_documents']}")
        print(f"contexts reconstruídos: {len(rebuilt)}")
        print("IDs dos contexts:", [chunk.chunk_id for chunk in rebuilt])
        print(f"Context Precision anterior: {row['context_precision']}")
        print(f"Context Recall anterior: {row['context_recall']}")
        print(f"Context Precision novo: {precision}")
        print(f"Context Recall novo: {recall}")

    for position, question_id in enumerate(c1_rows, start=1):
        if question_id in VALIDATION_IDS:
            continue
        if question_id in completed_ids:
            print(f"[{position}/100] {question_id}: já corrigida; pulando.")
            continue
        row = original_rows[question_id]
        precision, recall = score_row(row, reconstructed[question_id], precision_metric, recall_metric)
        corrected[question_id]["context_precision"] = "" if precision is None else str(precision)
        corrected[question_id]["context_recall"] = "" if recall is None else str(recall)
        completed_ids.add(question_id)
        print(f"[{position}/100] {question_id}: CP={precision}, CR={recall}")
        save_csv(OUTPUT_FILE, [corrected[key] for key in c1_rows if key in completed_ids])

    output_rows = [corrected[key] for key in c1_rows]
    save_csv(OUTPUT_FILE, output_rows)
    write_report(output_rows, original_rows, reconstructed)
    print(f"\nCSV corrigido: {OUTPUT_FILE}")
    print(f"Relatório: {REPORT_FILE}")


def write_report(
    corrected_rows: list[dict[str, str]],
    original_rows: dict[str, dict[str, str]],
    reconstructed: dict[str, list[Chunk]],
) -> None:
    new_precision = [number(row["context_precision"]) for row in corrected_rows]
    new_recall = [number(row["context_recall"]) for row in corrected_rows]
    old_precision = [number(original_rows[row["id"]]["context_precision"]) for row in corrected_rows]
    old_recall = [number(original_rows[row["id"]]["context_recall"]) for row in corrected_rows]
    context_counts = [len(reconstructed[row["id"]]) for row in corrected_rows]
    lines = [
        "# Correção RAGAS C1 — Contextos Individuais",
        "",
        f"- Questões únicas: {len(corrected_rows)}",
        f"- Avaliador: `{OPENAI_MODEL}`",
        f"- Embedding configurado: `{EMBEDDING_MODEL}`",
        f"- RAGAS: `{RAGAS_VERSION}`",
        "- Método: chamadas diretas `metric.score(...)` para Context Precision e Context Recall.",
        "- Reconstrução: correspondência literal dos chunks já persistidos no ChromaDB; `collection.query()` não foi chamado.",
        f"- Contextos por questão: mínimo={min(context_counts)}, máximo={max(context_counts)}, média={fmean(context_counts):.2f}.",
        f"- Média Context Precision anterior: {fmean(value for value in old_precision if value is not None):.6f}",
        f"- Média Context Precision nova: {fmean(value for value in new_precision if value is not None):.6f}",
        f"- Média Context Recall anterior: {fmean(value for value in old_recall if value is not None):.6f}",
        f"- Média Context Recall nova: {fmean(value for value in new_recall if value is not None):.6f}",
        "- Questões não reconstruídas exatamente: nenhuma (100/100 tiveram uma única decomposição literal).",
        f"- Execução: {datetime.now(timezone.utc).isoformat()}",
    ]
    REPORT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
