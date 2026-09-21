import csv
from collections import Counter

INPUT_FILE = "data/evaluation/golden_dataset_results.csv"


def main():
    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
        results = list(csv.DictReader(file))

    print("=" * 80)
    print("VERIFICAÇÃO DOS RESULTADOS DO C1")
    print("=" * 80)

    print()
    print("Colunas:")
    print(results[0].keys())

    print()
    print("Distribuição Top-1:")
    print(Counter(row["top1_correct"] for row in results))

    print()
    print("Distribuição Top-3:")
    print(Counter(row["top3_correct"] for row in results))

    print()
    print("Combinações:")
    print(
        Counter(
            (
                row["top1_correct"],
                row["top3_correct"]
            )
            for row in results
        )
    )

    print()
    print("Primeiros 10 registros:")
    for row in results[:10]:
        print(
            row["id"],
            "| Top-1:",
            row["top1_correct"],
            "| Top-3:",
            row["top3_correct"],
            "|",
            row["top1_document"],
            "|",
            row["top3_documents"]
        )


if __name__ == "__main__":
    main()