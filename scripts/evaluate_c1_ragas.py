import csv
import os
import time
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

BASE_DIR = Path("/home/helen-abdala/rag-corporate-knowledge-base/data/evaluation")

INPUT_FILE = BASE_DIR / "golden_dataset_results_c1.csv"

OUTPUT_CSV = BASE_DIR / "golden_dataset_ragas_c1.csv"
OUTPUT_REPORT = BASE_DIR / "golden_dataset_ragas_c1_report.md"

# testing
# MAX_QUESTIONS = 3
MAX_QUESTIONS = None

DELAY_SECONDS = 1

OPENAI_MODEL = "gpt-5-nano"
EMBEDDING_MODEL = "gemini-embedding-001"

# GPT-5 pode precisar de mais espaço para structured output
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
    """
    Ragas 0.4.x retorna MetricResult.

    Algumas métricas podem não disponibilizar reason,
    então tratamos isso sem interromper a execução.
    """

    reason = getattr(result, "reason", None)

    if reason is None:
        return ""

    return str(reason)


def get_score(result):
    return safe_float(
        getattr(result, "value", None)
    )


def split_contexts(context):
    """
    O CSV do C1 possui o contexto recuperado em uma única coluna.

    O script tenta reconstruir os documentos individuais usando
    separadores comuns.

    Se não encontrar separador, mantém o contexto como um único
    documento para evitar perder informação.
    """

    if not context:
        return []

    context = str(context).strip()

    separators = [
        "\n\n---\n\n",
        "\n---\n",
        "\n\n---\n",
        "\n\n### DOCUMENT",
        "\n### DOCUMENT",
    ]

    for separator in separators:
        if separator in context:
            parts = [
                part.strip()
                for part in context.split(separator)
                if part.strip()
            ]

            if len(parts) > 1:
                return parts

    return [context]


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


def append_report_header():
    with open(
        OUTPUT_REPORT,
        "w",
        encoding="utf-8",
    ) as file:

        file.write(
            "# C1 — Avaliação RAGAS\n\n"
        )

        file.write(
            "## Configuração\n\n"
        )

        file.write(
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
            f"{row['generated_answer']}\n\n"
        )

        file.write(
            "## Contexto recuperado\n\n"
        )

        for index, context in enumerate(contexts, start=1):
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
            f"| Métrica | Score | Tempo |\n"
            f"|---|---:|---:|\n"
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
    print("C1 — RAGAS EVALUATION")
    print("=" * 70)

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

    for question_id, result in previous_results.items():
        required_metrics = [
            "context_precision",
            "context_recall",
            "faithfulness",
            "answer_relevancy",
        ]

        completed = all(
            result.get(metric, "").strip() != ""
            for metric in required_metrics
        )

        if completed:
            processed_ids.add(question_id)

    for index, row in enumerate(dataset, start=1):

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
        answer = row["generated_answer"]
        reference = row["expected_answer"]

        contexts = split_contexts(
            row["retrieved_context"]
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

        # --------------------------------------------------------
        # Context Precision
        # --------------------------------------------------------

        print("→ Context Precision...")

        start = time.perf_counter()

        try:
            result = context_precision_metric.score(
                user_input=question,
                retrieved_contexts=contexts,
                reference=reference,
            )

            scores["context_precision"] = get_score(result)
            reasons["context_precision"] = get_reason(result)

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

        # --------------------------------------------------------
        # Context Recall
        # --------------------------------------------------------

        print("→ Context Recall...")

        start = time.perf_counter()

        try:
            result = context_recall_metric.score(
                user_input=question,
                retrieved_contexts=contexts,
                reference=reference,
            )

            scores["context_recall"] = get_score(result)
            reasons["context_recall"] = get_reason(result)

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

        # --------------------------------------------------------
        # Faithfulness
        # --------------------------------------------------------

        print("→ Faithfulness...")

        start = time.perf_counter()

        try:
            result = faithfulness_metric.score(
                user_input=question,
                response=answer,
                retrieved_contexts=contexts,
            )

            scores["faithfulness"] = get_score(result)
            reasons["faithfulness"] = get_reason(result)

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

        # --------------------------------------------------------
        # Answer Relevancy
        # --------------------------------------------------------

        print("→ Answer Relevancy...")

        start = time.perf_counter()

        try:
            result = answer_relevancy_metric.score(
                user_input=question,
                response=answer,
            )

            scores["answer_relevancy"] = get_score(result)
            reasons["answer_relevancy"] = get_reason(result)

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

        # --------------------------------------------------------
        # Save result
        # --------------------------------------------------------

        total_metric_time = sum(
            metric_times.values()
        )

        result_row = dict(row)

        result_row.update(
            {
                "context_precision": scores[
                    "context_precision"
                ],
                "context_recall": scores[
                    "context_recall"
                ],
                "faithfulness": scores[
                    "faithfulness"
                ],
                "answer_relevancy": scores[
                    "answer_relevancy"
                ],
                "evaluation_time_total": total_metric_time,
                "evaluation_error": any(
                    value is None
                    for value in scores.values()
                ),
            }
        )

        output_rows.append(result_row)

        save_csv(output_rows)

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
            time.sleep(DELAY_SECONDS)

    # ============================================================
    # SUMMARY
    # ============================================================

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