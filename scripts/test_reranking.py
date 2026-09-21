import csv

from app.retrieval.retrieval import search
from app.reranking.reranker import rerank


C1_FILE = "data/evaluation/golden_dataset_results.csv"
REWRITE_FILE = "data/evaluation/golden_dataset_rewritten.csv"

TOP_K_RETRIEVAL = 10
TOP_K_FINAL = 3
NUM_CASES = 5


def load_csv(file_path):
    with open(
        file_path,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        return list(csv.DictReader(file))


def main():
    c1_results = load_csv(C1_FILE)
    rewrite_results = load_csv(REWRITE_FILE)

    # ------------------------------------------------------------------
    # Seleciona casos em que:
    # Top-1 = errado
    # Top-3 = correto
    # ------------------------------------------------------------------

    candidates = [
        row
        for row in c1_results
        if row["top1_correct"] == "False"
        and row["top3_correct"] == "True"
    ]

    candidates = candidates[:NUM_CASES]

    rewrite_by_id = {
        row["id"]: row
        for row in rewrite_results
    }

    print("=" * 80)
    print("TESTE — C3: RERANKING EM CASOS COM TOP-1 INCORRETO")
    print("=" * 80)

    print()
    print(f"Candidatos disponíveis: {len(candidates)}")
    print(f"Casos selecionados: {len(candidates)}")

    for row in candidates:
        question_id = row["id"]

        question = row["question"]

        expected_sources = [
            source.strip()
            for source in row["expected_sources"].split(",")
            if source.strip()
        ]

        rewrite_row = rewrite_by_id.get(question_id)

        if not rewrite_row:
            print()
            print(f"{question_id}: rewrite não encontrado. Pulando.")
            continue

        rewritten_question = rewrite_row["rewritten_question"]

        print()
        print("=" * 80)
        print(question_id)
        print("=" * 80)

        print(f"Pergunta: {question}")
        print(f"Rewrite: {rewritten_question}")
        print(f"Fonte esperada: {', '.join(expected_sources)}")

        # ------------------------------------------------------------------
        # ChromaDB Top-10
        # ------------------------------------------------------------------

        retrieval_result = search(
            rewritten_question,
            top_k=TOP_K_RETRIEVAL
        )

        documents = retrieval_result["documents"][0]
        metadatas = retrieval_result["metadatas"][0]

        retrieved_documents = [
            {
                "document_id": metadata["document_id"],
                "content": document,
            }
            for document, metadata in zip(
                documents,
                metadatas
            )
        ]

        print()
        print("-" * 80)
        print("ANTES DO RERANKING — CHROMADB TOP-10")
        print("-" * 80)

        for position, item in enumerate(
            retrieved_documents,
            start=1
        ):
            marker = (
                " <-- ESPERADA"
                if item["document_id"] in expected_sources
                else ""
            )

            print(
                f"[{position}] "
                f"{item['document_id']}"
                f"{marker}"
            )

        # ------------------------------------------------------------------
        # BGE Reranker
        # ------------------------------------------------------------------

        reranked = rerank(
            rewritten_question,
            [
                item["content"]
                for item in retrieved_documents
            ]
        )

        reranked_documents = []

        for content, score in reranked:
            matching_item = next(
                item
                for item in retrieved_documents
                if item["content"] == content
            )

            reranked_documents.append(
                {
                    "document_id": matching_item["document_id"],
                    "content": content,
                    "score": score,
                }
            )

        print()
        print("-" * 80)
        print("DEPOIS DO RERANKING — BGE")
        print("-" * 80)

        for position, item in enumerate(
            reranked_documents,
            start=1
        ):
            marker = (
                " <-- ESPERADA"
                if item["document_id"] in expected_sources
                else ""
            )

            print(
                f"[{position}] "
                f"{item['document_id']} | "
                f"Score: {item['score']:.4f}"
                f"{marker}"
            )

        # ------------------------------------------------------------------
        # Top-3 final
        # ------------------------------------------------------------------

        final_documents = reranked_documents[:TOP_K_FINAL]

        final_ids = [
            item["document_id"]
            for item in final_documents
        ]

        top1_correct = (
            final_ids[0] in expected_sources
            if final_ids
            else False
        )

        top3_correct = any(
            document_id in expected_sources
            for document_id in final_ids
        )

        print()
        print("-" * 80)
        print("RESULTADO C3")
        print("-" * 80)

        print(
            f"Top-1 antes: "
            f"{row['top1_document']} "
            f"({'OK' if row['top1_correct'] == 'True' else 'ERRO'})"
        )

        print(
            f"Top-1 depois: "
            f"{final_ids[0] if final_ids else 'N/A'} "
            f"({'OK' if top1_correct else 'ERRO'})"
        )

        print(
            f"Top-3 depois: "
            f"{', '.join(final_ids)} "
            f"({'OK' if top3_correct else 'ERRO'})"
        )


if __name__ == "__main__":
    main()