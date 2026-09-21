"""Infraestrutura compartilhada pelos executores experimentais C2 e C3.

Não implementa recuperação ou geração: essas responsabilidades permanecem nas
arquiteturas já validadas em ``app.architectures``.
"""

from __future__ import annotations

import csv
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

import pandas as pd


INPUT_FILE = Path("data/evaluation/D01 - Dataset de Avaliação RAG – Helm Tech.xlsx")

RESULT_FIELDS = [
    "id",
    "category",
    "level",
    "question",
    "expected_answer",
    "expected_sources",
    "answer",
    "retrieved_contexts",
    "tool_calls",
    "decisions",
    "tool_call_count",
    "iterations",
    "latency_retrieval",
    "latency_generation",
    "latency_total",
    "top1_document",
    "top3_documents",
    "retrieved_document_count",
    "retrieved_source_ids",
    "error",
]


def load_questions(max_questions: int | None) -> list[dict[str, Any]]:
    dataframe = pd.read_excel(INPUT_FILE)
    if max_questions is not None:
        dataframe = dataframe.head(max_questions)
    return dataframe.to_dict(orient="records")


def load_previous_results(output_file: Path) -> dict[str, dict[str, str]]:
    if not output_file.exists():
        return {}
    with output_file.open("r", encoding="utf-8-sig", newline="") as file:
        return {row["id"]: row for row in csv.DictReader(file) if row.get("id")}


def is_complete(row: dict[str, str] | None) -> bool:
    """Uma linha com erro é deliberadamente elegível para reprocessamento."""
    return bool(row and not (row.get("error") or "").strip())


def save_results(output_file: Path, results: dict[str, dict[str, Any]]) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    ordered_results = list(results.values())
    with output_file.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=RESULT_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(ordered_results)


def save_metadata(
    metadata_file: Path,
    *,
    architecture: str,
    model_name: str,
    top_k: int,
    limit_name: str,
    limit_value: int,
) -> None:
    metadata = {
        "architecture": architecture,
        "model_name": model_name,
        "top_k": top_k,
        limit_name: limit_value,
        "execution_timestamp": datetime.now(timezone.utc).isoformat(),
    }
    metadata_file.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")


def run_experiment(
    *,
    architecture: str,
    runner: Callable[[str], dict[str, Any]],
    output_file: Path,
    metadata_file: Path,
    model_name: str,
    top_k: int,
    limit_name: str,
    limit_value: int,
    max_questions: int | None,
    delay_seconds: float,
    max_retries: int,
    retry_delay_seconds: float,
) -> None:
    questions = load_questions(max_questions)
    results = load_previous_results(output_file)
    save_metadata(
        metadata_file,
        architecture=architecture,
        model_name=model_name,
        top_k=top_k,
        limit_name=limit_name,
        limit_value=limit_value,
    )

    total = len(questions)
    print(f"\n{'=' * 60}\nAVALIAÇÃO {architecture} | {total} perguntas\n{'=' * 60}")

    for position, source_row in enumerate(questions, start=1):
        question_id = str(source_row["ID"])
        if is_complete(results.get(question_id)):
            print(f"{architecture} | {question_id} ({position}/{total}) — já processada; pulando.")
            continue

        print(f"\n{'=' * 60}\n{architecture} | {question_id} ({position}/{total})\n{'=' * 60}")
        print(f"Pergunta: {source_row['Pergunta']}")

        try:
            result = _run_with_retries(
                runner, str(source_row["Pergunta"]), max_retries, retry_delay_seconds
            )
            row = build_result_row(source_row, result, error="")
            _print_success(result)
        except Exception as error:
            row = build_result_row(source_row, None, error=str(error))
            print(f"ERRO em {question_id}: {error}")

        # Salva após cada pergunta e substitui uma eventual linha de erro do mesmo ID.
        results[question_id] = row
        save_results(output_file, results)
        print(f"Progresso: {position}/{total}")

        if position < total:
            time.sleep(delay_seconds)


def build_result_row(
    source_row: dict[str, Any],
    result: dict[str, Any] | None,
    *,
    error: str,
) -> dict[str, Any]:
    expected_sources = [item.strip() for item in str(source_row["Fonte"]).split(",")]
    result = result or {}
    contexts = result.get("retrieved_contexts", [])
    source_ids = _unique_in_order(item.get("document_id", "") for item in contexts)
    return {
        "id": str(source_row["ID"]),
        "category": source_row["Categoria"],
        "level": source_row["Nível"],
        "question": source_row["Pergunta"],
        "expected_answer": source_row["Resposta Esperada"],
        "expected_sources": ", ".join(expected_sources),
        "answer": result.get("answer", ""),
        "retrieved_contexts": _json(contexts),
        "tool_calls": _json(result.get("tool_calls", [])),
        "decisions": _json(result.get("decisions", [])),
        "tool_call_count": result.get("tool_call_count", 0),
        "iterations": result.get("iterations", 0),
        "latency_retrieval": result.get("latency_retrieval", 0),
        "latency_generation": result.get("latency_generation", 0),
        "latency_total": result.get("latency_total", 0),
        "top1_document": source_ids[0] if source_ids else "",
        "top3_documents": ", ".join(source_ids[:3]),
        "retrieved_document_count": len(contexts),
        "retrieved_source_ids": _json(source_ids),
        "error": error,
    }


def _run_with_retries(
    runner: Callable[[str], dict[str, Any]],
    question: str,
    max_retries: int,
    retry_delay_seconds: float,
) -> dict[str, Any]:
    last_error: Exception | None = None
    for attempt in range(1, max_retries + 1):
        try:
            return runner(question)
        except Exception as error:
            last_error = error
            print(f"Tentativa {attempt}/{max_retries} falhou: {error}")
            if attempt < max_retries:
                time.sleep(retry_delay_seconds)
    assert last_error is not None
    raise last_error


def _print_success(result: dict[str, Any]) -> None:
    print(f"Resposta: {result['answer']}")
    print("Documentos:", [item.get("document_id", "") for item in result["retrieved_contexts"]])
    print("Queries:", [call.get("query", "") for call in result["tool_calls"]])
    print(f"Chamadas da ferramenta: {result['tool_call_count']}")
    print(f"Iterações: {result['iterations']}")
    print(f"Latência retrieval: {result['latency_retrieval']:.3f}s")
    print(f"Latência generation: {result['latency_generation']:.3f}s")
    print(f"Latência total: {result['latency_total']:.3f}s")


def _unique_in_order(values: Any) -> list[str]:
    return list(dict.fromkeys(str(value) for value in values if value))


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, default=str)
