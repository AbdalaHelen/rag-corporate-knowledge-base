import csv
import os
import time

from app.retrieval.retrieval import search


INPUT_FILE = "data/evaluation/golden_dataset_rewritten.csv"
OUTPUT_FILE = "data/evaluation/golden_dataset_rewrite_results.csv"

TOP_K = 3
DELAY_SECONDS = 2

MAX_RETRIES = 5
INITIAL_RETRY_DELAY = 2


def normalize_sources(value):
    return [
        source.strip()
        for source in str(value).split(",")
        if source.strip()
    ]


def retry_operation(operation, operation_name):
    for attempt in range(MAX_RETRIES):
        try:
            return operation()

        except Exception as error:
            if attempt == MAX_RETRIES - 1:
                raise

            retry_delay = INITIAL_RETRY_DELAY * (2 ** attempt)

            print(
                f"  {operation_name} falhou "
                f"(tentativa {attempt + 1}/{MAX_RETRIES})."
            )

            print(
                f"  Tentando novamente em {retry_delay}s..."
            )

            time.sleep(retry_delay)


def load_dataset(input_file):
    with open(
        input_file,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        return list(csv.DictReader(file))


def save_results(results, output_file):
    if not results:
        return

    os.makedirs(
        os.path.dirname(output_file),
        exist_ok=True
    )

    fieldnames = results[0].keys()

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)


def main():

    dataset = load_dataset(INPUT_FILE)

    results = []

    print("=" * 80)
    print("AVALIAÇÃO — CENÁRIO 2: RAG + QUERY REWRITE")
    print("=" * 80)

    print(f"Perguntas: {len(dataset)}")
    print(f"Top-K: {TOP_K}")
    print()

    for index, row in enumerate(dataset, start=1):

        question_id = row["id"]
        question = row["question"]
        rewritten_question = row["rewritten_question"]

        expected_sources = normalize_sources(
            row["expected_sources"]
        )

        start_time = time.perf_counter()

        try:

            retrieval_result = retry_operation(
                lambda: search(
                    rewritten_question,
                    top_k=TOP_K
                ),
                "Retrieval"
            )

            documents = retrieval_result["metadatas"][0]

            retrieved_documents = [
                metadata["document_id"]
                for metadata in documents
            ]

            # Remove documentos duplicados mantendo a ordem
            retrieved_documents = list(
                dict.fromkeys(retrieved_documents)
            )

            top1_document = (
                retrieved_documents[0]
                if retrieved_documents
                else ""
            )

            top3_documents = retrieved_documents[:TOP_K]

            top1_correct = (
                top1_document in expected_sources
            )

            top3_correct = any(
                document in expected_sources
                for document in top3_documents
            )

            matched_sources = [
                source
                for source in expected_sources
                if source in top3_documents
            ]

            source_coverage = (
                len(matched_sources)
                / len(expected_sources)
                if expected_sources
                else 0
            )

            latency = (
                time.perf_counter()
                - start_time
            )

            result = {
                "id": question_id,
                "category": row["category"],
                "level": row["level"],
                "question": question,
                "rewritten_question": rewritten_question,
                "expected_sources": ",".join(
                    expected_sources
                ),
                "top1_document": top1_document,
                "top3_documents": ",".join(
                    top3_documents
                ),
                "top1_correct": int(top1_correct),
                "top3_correct": int(top3_correct),
                "sources_expected_count": len(
                    expected_sources
                ),
                "sources_retrieved_count": len(
                    matched_sources
                ),
                "source_coverage": source_coverage,
                "latency_seconds": latency,
            }

            results.append(result)

            print(
                f"[{index:03d}/{len(dataset)}] "
                f"{question_id} | "
                f"Top-1: "
                f"{'✓' if top1_correct else '✗'} | "
                f"Top-3: "
                f"{'✓' if top3_correct else '✗'} | "
                f"Coverage: "
                f"{source_coverage:.2%}"
            )

            # Salva após cada questão
            save_results(
                results,
                OUTPUT_FILE
            )

        except Exception as error:

            latency = (
                time.perf_counter()
                - start_time
            )

            print()
            print(
                f"ERRO na questão "
                f"{question_id}: {error}"
            )

            print(
                "Registrando erro e continuando..."
            )

            results.append({
                "id": question_id,
                "category": row["category"],
                "level": row["level"],
                "question": question,
                "rewritten_question": rewritten_question,
                "expected_sources": ",".join(
                    expected_sources
                ),
                "top1_document": "",
                "top3_documents": "",
                "top1_correct": "",
                "top3_correct": "",
                "sources_expected_count": len(
                    expected_sources
                ),
                "sources_retrieved_count": "",
                "source_coverage": "",
                "latency_seconds": latency,
            })

            save_results(
                results,
                OUTPUT_FILE
            )

        time.sleep(DELAY_SECONDS)

    print()

    print("=" * 80)
    print("RESULTADO")
    print("=" * 80)

    successful_results = [
        result
        for result in results
        if result["top1_correct"] != ""
    ]

    failed_results = [
        result
        for result in results
        if result["top1_correct"] == ""
    ]

    print(
        f"Questões no dataset: "
        f"{len(dataset)}"
    )

    print(
        f"Questões processadas: "
        f"{len(successful_results)}"
    )

    print(
        f"Questões com erro: "
        f"{len(failed_results)}"
    )

    if successful_results:

        top1_accuracy = sum(
            result["top1_correct"]
            for result in successful_results
        ) / len(successful_results)

        top3_accuracy = sum(
            result["top3_correct"]
            for result in successful_results
        ) / len(successful_results)

        average_coverage = sum(
            result["source_coverage"]
            for result in successful_results
        ) / len(successful_results)

        average_latency = sum(
            result["latency_seconds"]
            for result in successful_results
        ) / len(successful_results)

        print(
            f"Top-1 Accuracy: "
            f"{top1_accuracy:.2%}"
        )

        print(
            f"Top-3 Accuracy: "
            f"{top3_accuracy:.2%}"
        )

        print(
            f"Source Coverage: "
            f"{average_coverage:.2%}"
        )

        print(
            f"Average Latency: "
            f"{average_latency:.3f}s"
        )

    print()

    print(
        f"Resultados salvos em: "
        f"{OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()