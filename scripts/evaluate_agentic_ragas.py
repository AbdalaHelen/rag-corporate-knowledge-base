import csv
import json
import os
import time
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import AsyncOpenAI
from google import genai

from ragas.llms import llm_factory
from ragas.embeddings import GoogleEmbeddings
from ragas.metrics.collections import (
    ContextPrecision,
    ContextRecall,
    Faithfulness,
    AnswerRelevancy,
)


# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()

BASE_DIR = Path(
    "/home/helen-abdala/rag-corporate-knowledge-base/data/evaluation"
)

# Arquitetura recebida por argumento:
# python scripts/evaluate_agentic_ragas.py C2
# python scripts/evaluate_agentic_ragas.py C3

if len(sys.argv) != 2 or sys.argv[1] not in {"C2", "C3"}:
    raise RuntimeError(
        "Uso: python scripts/evaluate_agentic_ragas.py C2|C3"
    )

ARCHITECTURE = sys.argv[1]

INPUT_FILE = BASE_DIR / (
    f"golden_dataset_results_{ARCHITECTURE.lower()}.csv"
)

OUTPUT_CSV = BASE_DIR / (
    f"golden_dataset_ragas_{ARCHITECTURE.lower()}.csv"
)

OUTPUT_REPORT = BASE_DIR / (
    f"golden_dataset_ragas_{ARCHITECTURE.lower()}_report.md"
)

MAX_QUESTIONS = None
DELAY_SECONDS = 1

OPENAI_MODEL = "gpt-5-nano"
EMBEDDING_MODEL = "gemini-embedding-001"

MAX_TOKENS = 8192


# ============================================================
# CLIENTS
# ============================================================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY não encontrada no .env")

if not GOOGLE_API_KEY:
    raise RuntimeError("GOOGLE_API_KEY não encontrada no .env")


openai_client = AsyncOpenAI(
    api_key=OPENAI_API_KEY
)

google_client = genai.Client(
    api_key=GOOGLE_API_KEY
)


# ============================================================
# RAGAS MODELS
# ============================================================

evaluator_llm = llm_factory(
    OPENAI_MODEL,
    client=openai_client,
    max_tokens=MAX_TOKENS,
)

evaluator_embeddings = GoogleEmbeddings(
    client=google_client,
    model=EMBEDDING_MODEL,
)


# ============================================================
# METRICS
# ============================================================

context_precision_metric = ContextPrecision(
    llm=evaluator_llm
)

context_recall_metric = ContextRecall(
    llm=evaluator_llm
)

faithfulness_metric = Faithfulness(
    llm=evaluator_llm
)

answer_relevancy_metric = AnswerRelevancy(
    llm=evaluator_llm,
    embeddings=evaluator_embeddings,
)


# ============================================================
# HELPERS
# ============================================================

def safe_float(value):
    if value is None:
        return None

    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def get_reason(result):
    reason = getattr(result, "reason", None)

    if reason is None:
        return ""

    return str(reason)


def get_score(result):
    return safe_float(
        getattr(result, "value", None)
    )


def parse_contexts(value):
    """
    Converte o campo retrieved_contexts do CSV
    para uma lista de contextos.

    O C2/C3 salva os contextos como JSON.
    """

    if not value:
        return []

    value = str(value).strip()

    try:
        contexts = json.loads(value)

        if isinstance(contexts, list):
            return [
                str(context).strip()
                for context in contexts
                if str(context).strip()
            ]

    except json.JSONDecodeError:
        pass

    # Fallback para evitar perda de dados caso
    # algum registro esteja armazenado como texto simples.
    return [value]


def load_dataset():

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as file:

        return list(csv.DictReader(file))


def load_previous_results():

    if not OUTPUT_CSV.exists():
        return {}

    results = {}

    with open(
        OUTPUT_CSV,
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            results[row["id"]] = row

    return results


def save_csv(rows):

    if not rows:
        return

    fieldnames = list(rows[0].keys())

    with open(
        OUTPUT_CSV,
        "w",
        encoding="utf-8-sig",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(rows)


def format_score(value):

    if value is None:
        return "ERRO"

    return f"{value:.4f}"


# ============================================================
# REPORT
# ============================================================

def append_report_header():

    with open(
        OUTPUT_REPORT,
        "w",
        encoding="utf-8",
    ) as file:

        file.write(
            f"# {ARCHITECTURE} — Avaliação RAGAS\n\n"
        )

        file.write(
            "## Configuração\n\n"
        )

        file.write(
            f"- **Arquitetura:** `{ARCHITECTURE}`\n"
            f"- **Evaluator:** `{OPENAI_MODEL}`\n"
            f"- **Embedding:** `{EMBEDDING_MODEL}`\n"
            f"- **Ragas:** `0.4.3`\n"
            f"- **Dataset:** `Golden Dataset v1.0`\n"
            f"- **Métricas:** Context Precision, Context Recall, "
            f"Faithfulness, Answer Relevancy\n\n"
        )

        file.write(
            "---\n\n"
        )


def append_question_report(
    row,
    contexts,
    scores,
    reasons,
    metric_times,
):

    with open(
        OUTPUT_REPORT,
        "a",
        encoding="utf-8",
    ) as file:

        file.write(
            f"# {row['id']}\n\n"
        )

        file.write(
            "## Pergunta\n\n"
        )

        file.write(
            f"{row['question']}\n\n"
        )

        file.write(
            "## Resposta gerada\n\n"
        )

        file.write(
            f"{row['answer']}\n\n"
        )

        file.write(
            "## Contextos recuperados\n\n"
        )

        for index, context in enumerate(
            contexts,
            start=1,
        ):

            file.write(
                f"### Contexto {index}\n\n"
            )

            file.write(
                f"{context}\n\n"
            )

        file.write(
            "---\n\n"
        )

        file.write(
            "## Métricas\n\n"
        )

        file.write(
            "| Métrica | Score | Tempo |\n"
            "|---|---:|---:|\n"
        )

        metric_names = [
            "context_precision",
            "context_recall",
            "faithfulness",
            "answer_relevancy",
        ]

        display_names = {
            "context_precision": "Context Precision",
            "context_recall": "Context Recall",
            "faithfulness": "Faithfulness",
            "answer_relevancy": "Answer Relevancy",
        }

        for name in metric_names:

            file.write(
                f"| {display_names[name]} "
                f"| {format_score(scores.get(name))} "
                f"| {metric_times.get(name, 0):.2f}s |\n"
            )

        file.write("\n")

        file.write(
            "## Justificativas do evaluator\n\n"
        )

        for name in metric_names:

            file.write(
                f"### {display_names[name]}\n\n"
            )

            reason = reasons.get(name)

            if reason:

                file.write(
                    f"{reason}\n\n"
                )

            else:

                file.write(
                    "_Nenhuma justificativa retornada pelo Ragas._\n\n"
                )

        file.write(
            "---\n\n"
        )


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print(f"{ARCHITECTURE} — RAGAS EVALUATION")
    print("=" * 70)

    print(
        f"Input: {INPUT_FILE}"
    )

    print(
        f"Output: {OUTPUT_CSV}"
    )

    dataset = load_dataset()

    print(
        f"Dataset carregado: {len(dataset)} questões"
    )

    if MAX_QUESTIONS is not None:
        dataset = dataset[:MAX_QUESTIONS]

    print(
        f"Questões nesta execução: {len(dataset)}"
    )

    previous_results = load_previous_results()

    if previous_results:

        print(
            f"Resultados anteriores encontrados: "
            f"{len(previous_results)}"
        )

    append_report_header()

    output_rows = list(previous_results.values())

    processed_ids = set()

    required_metrics = [
        "context_precision",
        "context_recall",
        "faithfulness",
        "answer_relevancy",
    ]

    for question_id, result in previous_results.items():

        completed = all(
            result.get(metric, "").strip() != ""
            for metric in required_metrics
        )

        if completed:
            processed_ids.add(question_id)

    # ========================================================
    # QUESTIONS
    # ========================================================

    for index, row in enumerate(
        dataset,
        start=1,
    ):

        question_id = row["id"]

        if question_id in processed_ids:

            print(
                f"[{index}/{len(dataset)}] "
                f"{question_id} já processado. Pulando."
            )

            continue

        print()
        print("=" * 70)
        print(
            f"[{index}/{len(dataset)}] {question_id}"
        )
        print("=" * 70)

        question = row["question"]

        # C2/C3 usam "answer"
        answer = row["answer"]

        reference = row["expected_answer"]

        contexts = parse_contexts(
            row["retrieved_contexts"]
        )

        print(
            f"Contextos identificados: {len(contexts)}"
        )

        print(
            f"Pergunta: {question}"
        )

        scores = {}
        reasons = {}
        metric_times = {}

        # ====================================================
        # CONTEXT PRECISION
        # ====================================================

        print("→ Context Precision...")

        start = time.perf_counter()

        try:

            result = context_precision_metric.score(
                user_input=question,
                retrieved_contexts=contexts,
                reference=reference,
            )

            scores["context_precision"] = get_score(
                result
            )

            reasons["context_precision"] = get_reason(
                result
            )

        except Exception as error:

            scores["context_precision"] = None

            reasons["context_precision"] = (
                f"ERRO: {type(error).__name__}: {error}"
            )

        metric_times["context_precision"] = (
            time.perf_counter() - start
        )

        print(
            f"   {format_score(scores['context_precision'])}"
        )

        # ====================================================
        # CONTEXT RECALL
        # ====================================================

        print("→ Context Recall...")

        start = time.perf_counter()

        try:

            result = context_recall_metric.score(
                user_input=question,
                retrieved_contexts=contexts,
                reference=reference,
            )

            scores["context_recall"] = get_score(
                result
            )

            reasons["context_recall"] = get_reason(
                result
            )

        except Exception as error:

            scores["context_recall"] = None

            reasons["context_recall"] = (
                f"ERRO: {type(error).__name__}: {error}"
            )

        metric_times["context_recall"] = (
            time.perf_counter() - start
        )

        print(
            f"   {format_score(scores['context_recall'])}"
        )

        # ====================================================
        # FAITHFULNESS
        # ====================================================

        print("→ Faithfulness...")

        start = time.perf_counter()

        try:

            result = faithfulness_metric.score(
                user_input=question,
                response=answer,
                retrieved_contexts=contexts,
            )

            scores["faithfulness"] = get_score(
                result
            )

            reasons["faithfulness"] = get_reason(
                result
            )

        except Exception as error:

            scores["faithfulness"] = None

            reasons["faithfulness"] = (
                f"ERRO: {type(error).__name__}: {error}"
            )

        metric_times["faithfulness"] = (
            time.perf_counter() - start
        )

        print(
            f"   {format_score(scores['faithfulness'])}"
        )

        # ====================================================
        # ANSWER RELEVANCY
        # ====================================================

        print("→ Answer Relevancy...")

        start = time.perf_counter()

        try:

            result = answer_relevancy_metric.score(
                user_input=question,
                response=answer,
            )

            scores["answer_relevancy"] = get_score(
                result
            )

            reasons["answer_relevancy"] = get_reason(
                result
            )

        except Exception as error:

            scores["answer_relevancy"] = None

            reasons["answer_relevancy"] = (
                f"ERRO: {type(error).__name__}: {error}"
            )

        metric_times["answer_relevancy"] = (
            time.perf_counter() - start
        )

        print(
            f"   {format_score(scores['answer_relevancy'])}"
        )

        # ====================================================
        # SAVE
        # ====================================================

        total_metric_time = sum(
            metric_times.values()
        )

        result_row = dict(row)

        result_row.update(
            {
                "context_precision":
                    scores["context_precision"],

                "context_recall":
                    scores["context_recall"],

                "faithfulness":
                    scores["faithfulness"],

                "answer_relevancy":
                    scores["answer_relevancy"],

                "evaluation_time_total":
                    total_metric_time,

                "evaluation_error":
                    any(
                        value is None
                        for value in scores.values()
                    ),
            }
        )

        output_rows.append(
            result_row
        )

        save_csv(
            output_rows
        )

        append_question_report(
            row=row,
            contexts=contexts,
            scores=scores,
            reasons=reasons,
            metric_times=metric_times,
        )

        print(
            f"✓ {question_id} salvo."
        )

        if DELAY_SECONDS > 0:
            time.sleep(
                DELAY_SECONDS
            )

    # ========================================================
    # SUMMARY
    # ========================================================

    print()
    print("=" * 70)
    print("EXECUÇÃO FINALIZADA")
    print("=" * 70)

    print(
        f"CSV: {OUTPUT_CSV}"
    )

    print(
        f"Relatório: {OUTPUT_REPORT}"
    )

    print(
        f"Questões processadas nesta execução: "
        f"{len(dataset)}"
    )


if __name__ == "__main__":
    main()