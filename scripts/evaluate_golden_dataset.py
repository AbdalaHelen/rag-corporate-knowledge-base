import time
from pathlib import Path

import pandas as pd

from app.retrieval.retrieval import search


# ==================================================
# CONFIGURAÇÃO
# ==================================================

INPUT_FILE = (
    "data/evaluation/D01 - Dataset de Avaliação RAG – Helm Tech.xlsx"
)

OUTPUT_FILE = (
    "data/evaluation/golden_dataset_results.csv"
)

TOP_K = 3

# Tempo entre as perguntas para reduzir risco de 429
DELAY_SECONDS = 1


# ==================================================
# CARREGA DATASET
# ==================================================

df = pd.read_excel(
    INPUT_FILE
)

print()
print("=" * 80)
print("AVALIAÇÃO DO GOLDEN DATASET")
print("=" * 80)

print(
    f"Perguntas encontradas: {len(df)}"
)


# ==================================================
# PREPARA RESULTADOS
# ==================================================

results = []


# ==================================================
# AVALIAÇÃO
# ==================================================

for index, row in df.iterrows():

    question_id = row["ID"]

    question = row["Pergunta"]

    # Fonte pode conter uma ou mais fontes:
    #
    # P01
    # P06,PR01
    # P03,P08
    #
    expected_sources = [
        source.strip()
        for source in str(row["Fonte"]).split(",")
    ]

    print()
    print(
        f"[{index + 1}/{len(df)}] "
        f"{question_id}"
    )

    start_time = time.time()

    try:

        # ==================================================
        # RETRIEVAL
        # ==================================================

        retrieval = search(
            question,
            top_k=TOP_K
        )

        documents = retrieval[
            "metadatas"
        ][0]

        retrieved_documents = [
            metadata["document_id"]
            for metadata in documents
        ]

        retrieved_documents = list(
            dict.fromkeys(
                retrieved_documents
            )
        )

        # ==================================================
        # TOP-1
        # ==================================================

        top1_document = (
            retrieved_documents[0]
            if retrieved_documents
            else ""
        )

        top1_correct = (
            top1_document
            in expected_sources
        )

        # ==================================================
        # TOP-3
        # ==================================================

        retrieved_set = set(
            retrieved_documents
        )

        expected_set = set(
            expected_sources
        )

        matched_sources = (
            retrieved_set
            & expected_set
        )

        top3_correct = (
            len(matched_sources) > 0
        )

        # ==================================================
        # COBERTURA DAS FONTES
        # ==================================================

        sources_retrieved_count = (
            len(matched_sources)
        )

        sources_expected_count = (
            len(expected_set)
        )

        source_coverage = (
            sources_retrieved_count
            / sources_expected_count
            if sources_expected_count > 0
            else 0
        )

        # ==================================================
        # LATÊNCIA
        # ==================================================

        latency = (
            time.time()
            - start_time
        )

        # ==================================================
        # RESULTADO
        # ==================================================

        result = {

            "id":
                question_id,

            "category":
                row["Categoria"],

            "level":
                row["Nível"],

            "question":
                question,

            "expected_sources":
                ", ".join(
                    expected_sources
                ),

            "top1_document":
                top1_document,

            "top3_documents":
                ", ".join(
                    retrieved_documents
                ),

            "top1_correct":
                top1_correct,

            "top3_correct":
                top3_correct,

            "sources_expected_count":
                sources_expected_count,

            "sources_retrieved_count":
                sources_retrieved_count,

            "source_coverage":
                round(
                    source_coverage,
                    3
                ),

            "latency_seconds":
                round(
                    latency,
                    3
                )
        }

        results.append(
            result
        )

    except Exception as error:

        print()
        print(
            f"ERRO na pergunta "
            f"{question_id}:"
        )

        print(error)

        # ==================================================
        # SALVA RESULTADOS PARCIAIS
        # ==================================================

        if results:

            partial_df = pd.DataFrame(
                results
            )

            partial_df.to_csv(
                OUTPUT_FILE,
                index=False,
                encoding="utf-8-sig"
            )

            print()
            print(
                f"Resultados parciais "
                f"salvos em: {OUTPUT_FILE}"
            )

        raise

    # ==================================================
    # SALVAMENTO INCREMENTAL
    # ==================================================

    partial_df = pd.DataFrame(
        results
    )

    partial_df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    # ==================================================
    # DELAY
    # ==================================================

    if index < len(df) - 1:

        time.sleep(
            DELAY_SECONDS
        )


# ==================================================
# DATAFRAME FINAL
# ==================================================

results_df = pd.DataFrame(
    results
)


# ==================================================
# MÉTRICAS GERAIS
# ==================================================

top1_accuracy = (
    results_df["top1_correct"]
    .mean()
)

top3_accuracy = (
    results_df["top3_correct"]
    .mean()
)

average_latency = (
    results_df["latency_seconds"]
    .mean()
)

average_source_coverage = (
    results_df["source_coverage"]
    .mean()
)


# ==================================================
# MÉTRICAS MULTI-DOCUMENTO
# ==================================================

multi_document_df = (
    results_df[
        results_df["sources_expected_count"] > 1
    ]
)

if len(multi_document_df) > 0:

    multi_document_coverage = (
        multi_document_df[
            "source_coverage"
        ].mean()
    )

else:

    multi_document_coverage = 0


# ==================================================
# SALVA RESULTADO FINAL
# ==================================================

results_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)


# ==================================================
# RESULTADOS
# ==================================================

print()
print("=" * 80)
print("RESULTADOS")
print("=" * 80)

print(
    f"Perguntas avaliadas: "
    f"{len(results_df)}"
)

print(
    f"Top-1 Accuracy: "
    f"{top1_accuracy:.2%}"
)

print(
    f"Top-3 Accuracy: "
    f"{top3_accuracy:.2%}"
)

print(
    f"Latência média: "
    f"{average_latency:.2f}s"
)

print(
    f"Cobertura média das fontes: "
    f"{average_source_coverage:.2%}"
)

print(
    f"Cobertura multi-documento: "
    f"{multi_document_coverage:.2%}"
)

print()
print(
    f"Arquivo salvo em:"
)

print(
    OUTPUT_FILE
)