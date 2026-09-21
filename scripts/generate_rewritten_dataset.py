import csv
import os
import time

import openpyxl

from app.rewrite.rewrite import rewrite_query


INPUT_FILE = "data/evaluation/D01 - Dataset de Avaliação RAG – Helm Tech.xlsx"
OUTPUT_FILE = "data/evaluation/golden_dataset_rewritten.csv"

DELAY_SECONDS = 2
MAX_RETRIES_503 = 4


def load_existing_results():
    """Carrega as reformulações já geradas para permitir retomada."""
    if not os.path.exists(OUTPUT_FILE):
        return []

    with open(OUTPUT_FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_results(results):
    """Salva o progresso atual no CSV."""
    if not results:
        return

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    fieldnames = [
        "id",
        "category",
        "level",
        "question",
        "rewritten_question",
        "expected_sources",
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)


def rewrite_with_retry(question: str, max_retries: int = MAX_RETRIES_503) -> str:
    """
    Executa o Query Rewrite com retry apenas para erros 503.

    503 / UNAVAILABLE:
        Erro temporário de disponibilidade do modelo.
        Faz novas tentativas com backoff exponencial.

    429 / RESOURCE_EXHAUSTED:
        Erro de quota.
        Não faz retry e interrompe a execução.

    Outros erros:
        Não faz retry e interrompe a execução.
    """

    for attempt in range(max_retries + 1):

        try:
            return rewrite_query(question)

        except Exception as error:
            error_message = str(error)

            # ---------------------------------------------------------
            # Quota excedida
            # ---------------------------------------------------------
            if "RESOURCE_EXHAUSTED" in error_message:
                print()
                print("QUOTA EXCEDIDA.")
                print("Não será realizada nova tentativa.")
                raise error

            # ---------------------------------------------------------
            # Modelo temporariamente indisponível
            # ---------------------------------------------------------
            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt == max_retries:
                    print()
                    print(
                        f"503 persistente após "
                        f"{max_retries + 1} tentativas."
                    )
                    raise error

                wait_seconds = 5 * (2 ** attempt)

                print(
                    f"   503 UNAVAILABLE. "
                    f"Tentativa {attempt + 1}/{max_retries + 1}. "
                    f"Aguardando {wait_seconds}s..."
                )

                time.sleep(wait_seconds)

                continue

            # ---------------------------------------------------------
            # Outros erros
            # ---------------------------------------------------------
            raise error


def main():

    # ================================================================
    # CARREGAMENTO DO DATASET
    # ================================================================

    workbook = openpyxl.load_workbook(INPUT_FILE)
    sheet = workbook.active

    rows = list(sheet.iter_rows(values_only=True))

    headers = rows[0]

    dataset = [
        dict(zip(headers, row))
        for row in rows[1:]
    ]

    # ================================================================
    # CARREGAMENTO DO PROGRESSO
    # ================================================================

    results = load_existing_results()

    processed_ids = {
        result["id"]
        for result in results
    }

    # ================================================================
    # INFORMAÇÕES DA EXECUÇÃO
    # ================================================================

    print("=" * 80)
    print("GERAÇÃO DO DATASET — QUERY REWRITE")
    print("=" * 80)

    print(f"Perguntas: {len(dataset)}")
    print(f"Já processadas: {len(processed_ids)}")
    print(f"Pendentes: {len(dataset) - len(processed_ids)}")
    print()

    # ================================================================
    # PROCESSAMENTO
    # ================================================================

    for index, row in enumerate(dataset, start=1):

        question_id = row["ID"]

        # ------------------------------------------------------------
        # Pula perguntas já processadas
        # ------------------------------------------------------------

        if question_id in processed_ids:
            continue

        question = row["Pergunta"]

        try:

            # --------------------------------------------------------
            # Query Rewrite
            # --------------------------------------------------------

            rewritten_question = rewrite_with_retry(question)

            # --------------------------------------------------------
            # Resultado
            # --------------------------------------------------------

            result = {
                "id": question_id,
                "category": row["Categoria"],
                "level": row["Nível"],
                "question": question,
                "rewritten_question": rewritten_question,
                "expected_sources": row["Fonte"],
            }

            results.append(result)

            processed_ids.add(question_id)

            # --------------------------------------------------------
            # Salva imediatamente para permitir retomada
            # --------------------------------------------------------

            save_results(results)

            print(
                f"[{index:03d}/{len(dataset)}] "
                f"{question_id} | "
                f"{rewritten_question}"
            )

        except Exception as error:

            print()
            print(f"ERRO na questão {question_id}: {error}")
            print()
            print("Execução interrompida.")
            print("O progresso já foi salvo.")
            break

        # ------------------------------------------------------------
        # Pequeno intervalo entre chamadas
        # ------------------------------------------------------------

        time.sleep(DELAY_SECONDS)

    # ================================================================
    # RESULTADO FINAL
    # ================================================================

    print()
    print("=" * 80)
    print("RESULTADO")
    print("=" * 80)

    print(
        f"Reformulações geradas: "
        f"{len(results)}/{len(dataset)}"
    )

    print(
        f"Dataset salvo em: "
        f"{OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()