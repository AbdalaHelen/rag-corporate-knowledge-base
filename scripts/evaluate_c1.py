import time

import pandas as pd

from app.retrieval.retrieval import search
from app.generation.generation import generate_answer


# ==================================================
# CONFIGURAÇÃO
# ==================================================

INPUT_FILE = (
    "data/evaluation/D01 - Dataset de Avaliação RAG – Helm Tech.xlsx"
)

# Durante o teste, use um arquivo separado.
# Depois, para o experimento oficial, volte para:
# golden_dataset_results_c1.csv
OUTPUT_FILE = (
    "data/evaluation/golden_dataset_results_c1.csv"
)

TOP_K = 3

# Use 3 para teste.
# Use None para executar as 100 perguntas.
MAX_QUESTIONS = None

# Tempo entre as perguntas para reduzir risco de 429/503
DELAY_SECONDS = 2

# Tentativas adicionais caso o Gemini retorne erro temporário
MAX_GENERATION_RETRIES = 3

# Tempo de espera entre tentativas de geração
RETRY_DELAY_SECONDS = 10


# ==================================================
# CARREGA DATASET
# ==================================================

df = pd.read_excel(
    INPUT_FILE
)

if MAX_QUESTIONS is not None:
    df = df.head(MAX_QUESTIONS)

print()
print("=" * 80)
print("AVALIAÇÃO DO GOLDEN DATASET - C1")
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
    expected_answer = row["Resposta Esperada"]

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

    try:

        # ==================================================
        # RETRIEVAL
        # ==================================================

        retrieval_start_time = time.time()

        retrieval = search(
            question,
            top_k=TOP_K
        )

        latency_retrieval = (
            time.time()
            - retrieval_start_time
        )

        documents = retrieval[
            "metadatas"
        ][0]

        retrieved_documents = [
            metadata["document_id"]
            for metadata in documents
        ]

        # Remove documentos duplicados,
        # preservando a ordem original.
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
        # CONTEXTO PARA GERAÇÃO
        # ==================================================

        context = "\n\n".join(
            retrieval["documents"][0]
        )

        # ==================================================
        # GERAÇÃO DA RESPOSTA
        # ==================================================

        generation_start_time = time.time()

        generated_answer = None

        for attempt in range(
            1,
            MAX_GENERATION_RETRIES + 1
        ):

            try:

                generated_answer = generate_answer(
                    question=question,
                    context=context
                )

                break

            except Exception as error:

                print(
                    f"  Erro na geração "
                    f"(tentativa "
                    f"{attempt}/"
                    f"{MAX_GENERATION_RETRIES}):"
                )

                print(
                    f"  {error}"
                )

                if attempt < MAX_GENERATION_RETRIES:

                    print(
                        f"  Aguardando "
                        f"{RETRY_DELAY_SECONDS}s "
                        f"antes de tentar novamente..."
                    )

                    time.sleep(
                        RETRY_DELAY_SECONDS
                    )

                else:

                    raise

        latency_generation = (
            time.time()
            - generation_start_time
        )

        # ==================================================
        # LATÊNCIA TOTAL
        # ==================================================

        latency_total = (
            latency_retrieval
            + latency_generation
        )

        # ==================================================
        # RESULTADO
        # ==================================================

        result = {

            # ----------------------------------------------
            # IDENTIFICAÇÃO
            # ----------------------------------------------

            "id":
                question_id,

            "category":
                row["Categoria"],

            "level":
                row["Nível"],

            "question":
                question,

            # ----------------------------------------------
            # RESPOSTA ESPERADA
            # ----------------------------------------------

            "expected_answer":
                expected_answer,

            # ----------------------------------------------
            # FONTES ESPERADAS
            # ----------------------------------------------

            "expected_sources":
                ", ".join(
                    expected_sources
                ),

            # ----------------------------------------------
            # RETRIEVAL
            # ----------------------------------------------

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

            # ----------------------------------------------
            # CONTEXTO
            # ----------------------------------------------

            "retrieved_context":
                context,

            # ----------------------------------------------
            # GERAÇÃO
            # ----------------------------------------------

            "generated_answer":
                generated_answer,

            # ----------------------------------------------
            # LATÊNCIA
            # ----------------------------------------------

            "latency_retrieval":
                round(
                    latency_retrieval,
                    3
                ),

            "latency_generation":
                round(
                    latency_generation,
                    3
                ),

            "latency_total":
                round(
                    latency_total,
                    3
                )
        }

        results.append(
            result
        )

        # ==================================================
        # RESULTADO DA PERGUNTA
        # ==================================================

        print(
            f"  Retrieval: "
            f"{latency_retrieval:.2f}s"
        )

        print(
            f"  Geração: "
            f"{latency_generation:.2f}s"
        )

        print(
            f"  Total: "
            f"{latency_total:.2f}s"
        )

        print(
            f"  Top-1: "
            f"{'OK' if top1_correct else 'ERRO'}"
        )

        print(
            f"  Top-3: "
            f"{'OK' if top3_correct else 'ERRO'}"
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

    print(
        f"  Resultado salvo."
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
# MÉTRICAS DE RETRIEVAL
# ==================================================

top1_accuracy = (
    results_df["top1_correct"]
    .mean()
)

top3_accuracy = (
    results_df["top3_correct"]
    .mean()
)

average_retrieval_latency = (
    results_df["latency_retrieval"]
    .mean()
)

average_generation_latency = (
    results_df["latency_generation"]
    .mean()
)

average_total_latency = (
    results_df["latency_total"]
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
print("RESULTADOS - C1")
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
    f"Latência média retrieval: "
    f"{average_retrieval_latency:.2f}s"
)

print(
    f"Latência média geração: "
    f"{average_generation_latency:.2f}s"
)

print(
    f"Latência média total: "
    f"{average_total_latency:.2f}s"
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
    "Arquivo salvo em:"
)

print(
    OUTPUT_FILE
)