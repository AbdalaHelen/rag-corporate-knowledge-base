"""Executa a avaliação experimental de C2 no Golden Dataset.

Cada pergunta é enviada exatamente a ``run_c2(question)``. Este executor não
executa RAGAS e persiste o CSV após cada tentativa para permitir retomada.
"""

from __future__ import annotations

import csv
import json
import sys
import time
from pathlib import Path
from typing import Any

import pandas as pd

# Permite tanto ``python -m scripts.evaluate_c2`` quanto execução direta.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.architectures import run_c2


INPUT_FILE = Path("data/evaluation/D01 - Dataset de Avaliação RAG – Helm Tech.xlsx")
OUTPUT_FILE = Path("data/evaluation/golden_dataset_results_c2.csv")

# None executa Q001-Q100.
MAX_QUESTIONS = None
DELAY_SECONDS = 20

FIELDS = [
    "id", "category", "level", "question", "expected_answer", "expected_sources",
    "answer", "retrieved_contexts", "top1_document", "top3_documents",
    "sources_retrieved_count", "tool_calls", "decisions", "tool_call_count",
    "iterations", "latency_retrieval", "latency_generation", "latency_total",
    "top1_correct", "top3_correct", "source_coverage", "error",
]


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, default=str)


def _expected_sources(value: Any) -> list[str]:
    """Mantém a mesma separação de fontes usada pelo avaliador C1."""
    return [source.strip() for source in str(value).split(",") if source.strip()]


def _unique_document_ids(contexts: list[dict[str, Any]]) -> list[str]:
    # C1 remove duplicados preservando a ordem antes de calcular Top-1/Top-3.
    return list(dict.fromkeys(
        str(context.get("document_id", ""))
        for context in contexts if context.get("document_id")
    ))


def _metrics(contexts: list[dict[str, Any]], expected_sources: list[str]) -> dict[str, Any]:
    """Replica a lógica de recuperação do C1 para comparação entre arquiteturas."""
    retrieved_documents = _unique_document_ids(contexts)
    expected_set = set(expected_sources)
    matched_sources = set(retrieved_documents) & expected_set
    top1_document = retrieved_documents[0] if retrieved_documents else ""
    return {
        "top1_document": top1_document,
        "top3_documents": ", ".join(retrieved_documents),
        "sources_retrieved_count": len(matched_sources),
        "top1_correct": top1_document in expected_sources,
        "top3_correct": len(matched_sources) > 0,
        "source_coverage": round(len(matched_sources) / len(expected_set), 3) if expected_set else 0,
    }


def _build_row(source: dict[str, Any], result: dict[str, Any] | None, error: str) -> dict[str, Any]:
    expected_sources = _expected_sources(source["Fonte"])
    result = result or {}
    contexts = result.get("retrieved_contexts", [])
    if not isinstance(contexts, list):
        contexts = []
    return {
        "id": str(source["ID"]),
        "category": source["Categoria"],
        "level": source["Nível"],
        "question": source["Pergunta"],
        "expected_answer": source["Resposta Esperada"],
        "expected_sources": ", ".join(expected_sources),
        "answer": result.get("answer", ""),
        "retrieved_contexts": _json(contexts),
        **_metrics(contexts, expected_sources),
        "tool_calls": _json(result.get("tool_calls", [])),
        "decisions": _json(result.get("decisions", [])),
        "tool_call_count": result.get("tool_call_count", 0),
        "iterations": result.get("iterations", 0),
        "latency_retrieval": result.get("latency_retrieval", 0),
        "latency_generation": result.get("latency_generation", 0),
        "latency_total": result.get("latency_total", 0),
        "error": error,
    }


def _load_results() -> dict[str, dict[str, str]]:
    if not OUTPUT_FILE.exists():
        return {}
    with OUTPUT_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        return {row["id"]: row for row in csv.DictReader(file) if row.get("id")}


def _json_field(row: dict[str, str], field: str) -> Any:
    try:
        return json.loads(row.get(field, "[]"))
    except json.JSONDecodeError:
        return []


def _normalise_existing(source: dict[str, Any], row: dict[str, str]) -> dict[str, Any]:
    """Atualiza somente o formato de uma linha concluída, sem reexecutar C2."""
    return _build_row(
        source,
        {
            "answer": row.get("answer", ""),
            "retrieved_contexts": _json_field(row, "retrieved_contexts"),
            "tool_calls": _json_field(row, "tool_calls"),
            "decisions": _json_field(row, "decisions"),
            "tool_call_count": row.get("tool_call_count", 0),
            "iterations": row.get("iterations", 0),
            "latency_retrieval": row.get("latency_retrieval", 0),
            "latency_generation": row.get("latency_generation", 0),
            "latency_total": row.get("latency_total", 0),
        },
        error="",
    )


def _save_results(results: dict[str, dict[str, Any]], questions: list[dict[str, Any]]) -> None:
    """Escreve em Q001-Q100 e preserva linhas existentes fora do recorte atual."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    ids = [str(question["ID"]) for question in questions]
    ordered_ids = [
        question_id
        for question_id in ids
        if question_id in results
    ]
    ordered_ids += [
        question_id
        for question_id in results
        if question_id not in ordered_ids
    ]
    with OUTPUT_FILE.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(results[question_id] for question_id in ordered_ids)


def _is_complete(row: dict[str, str] | None) -> bool:
    return bool(row and not row.get("error", "").strip())


def _print_question(question_id: str, result: dict[str, Any]) -> None:
    contexts = result.get("retrieved_contexts", [])
    calls = result.get("tool_calls", [])
    print("\n" + "=" * 50)
    print(f"C2 | {question_id}")
    print("=" * 50)
    print("Resposta:")
    print(result.get("answer", ""))
    print("Documentos:")
    print([context.get("document_id", "") for context in contexts])
    print("Queries:")
    print([call.get("query", "") for call in calls])
    print(f"Chamadas: {result.get('tool_call_count', 0)}")
    print(f"Iterações: {result.get('iterations', 0)}")
    print(
        "Latências: "
        f"retrieval={result.get('latency_retrieval', 0):.3f}s "
        f"generation={result.get('latency_generation', 0):.3f}s "
        f"total={result.get('latency_total', 0):.3f}s"
    )


def _number(row: dict[str, Any], field: str) -> float:
    try:
        return float(row.get(field, 0) or 0)
    except (TypeError, ValueError):
        return 0.0


def _print_summary(results: dict[str, dict[str, Any]], questions: list[dict[str, Any]]) -> None:
    selected = [results.get(str(question["ID"])) for question in questions]
    completed = [row for row in selected if _is_complete(row)]
    errors = [row for row in selected if row and not _is_complete(row)]

    def average(field: str) -> float:
        return sum(_number(row, field) for row in completed) / len(completed) if completed else 0

    def ratio(field: str) -> float:
        return sum(str(row.get(field, "")).lower() == "true" for row in completed) / len(completed) if completed else 0

    print("\n" + "=" * 50)
    print("RESUMO C2")
    print("=" * 50)
    print(f"Total de questões: {len(questions)}")
    print(f"Concluídas: {len(completed)}")
    print(f"Com erro: {len(errors)}")
    print(f"Quantidade média de tool calls: {average('tool_call_count'):.3f}")
    print(f"Quantidade de questões com 0 tool calls: {sum(_number(row, 'tool_call_count') == 0 for row in completed)}")
    print(f"Quantidade de questões com 1 tool call: {sum(_number(row, 'tool_call_count') == 1 for row in completed)}")
    print(f"Média de latência retrieval: {average('latency_retrieval'):.3f}s")
    print(f"Média de latência generation: {average('latency_generation'):.3f}s")
    print(f"Média de latência total: {average('latency_total'):.3f}s")
    print(f"Top-1 Accuracy: {ratio('top1_correct'):.3%}")
    print(f"Top-3 Accuracy: {ratio('top3_correct'):.3%}")
    print(f"Source Coverage: {average('source_coverage'):.3%}")


def main() -> None:
    dataframe = pd.read_excel(INPUT_FILE)
    if MAX_QUESTIONS is not None:
        dataframe = dataframe.head(MAX_QUESTIONS)
    questions = dataframe.to_dict(orient="records")
    results = _load_results()

    for position, source in enumerate(questions, start=1):
        question_id = str(source["ID"])
        if _is_complete(results.get(question_id)):
            results[question_id] = _normalise_existing(source, results[question_id])
            print(f"C2 | {question_id} ({position}/{len(questions)}) já concluída; pulando.")
            continue

        print("\n" + "=" * 50)
        print(f"C2 | {question_id}")
        print("=" * 50)
        print("Pergunta:")
        print(source["Pergunta"])
        try:
            # Não passe parâmetros: a chamada deve ser exatamente a C2 validada.
            result = run_c2(str(source["Pergunta"]))
            results[question_id] = _build_row(source, result, error="")
            _print_question(question_id, result)
        except Exception as error:
            results[question_id] = _build_row(source, None, error=str(error))
            print(f"ERRO em {question_id}: {error}")

        _save_results(results, questions)
        print(f"Resultado salvo ({position}/{len(questions)}).")
        if position < len(questions):
            time.sleep(DELAY_SECONDS)

    # Também persiste normalizações de linhas já concluídas ao retomar.
    _save_results(results, questions)
    _print_summary(results, questions)


if __name__ == "__main__":
    main()
