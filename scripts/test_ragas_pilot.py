import os
import pandas as pd

from dotenv import load_dotenv
from openai import AsyncOpenAI

from ragas.llms import llm_factory
from ragas.metrics.collections import Faithfulness


# ============================================================
# Configuração
# ============================================================

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY não encontrada")



CSV_PATH = "/home/helen-abdala/rag-corporate-knowledge-base/data/evaluation/golden_dataset_results_c1.csv"

OUTPUT_PATH = "/home/helen-abdala/rag-corporate-knowledge-base/data/evaluation/golden_dataset_ragas_pilot.csv"

# ============================================================
# Questões do piloto
# ============================================================

PILOT_IDS = [
    "Q006",
    "Q043",
    "Q048",
    "Q059",
    "Q070",
    "Q079",
    "Q090",
    "Q092",
    "Q096",
    "Q100",
]


# ============================================================
# LLM avaliador
# ============================================================

client = AsyncOpenAI(
    api_key=api_key
)

evaluator_llm = llm_factory(
    "gpt-5-nano",
    client=client,
    max_tokens=4096,
)

print("GPT-5 nano configurado.")


# ============================================================
# Métrica
# ============================================================

faithfulness_metric = Faithfulness(
    llm=evaluator_llm
)


# ============================================================
# Carrega resultados do C1
# ============================================================

df = pd.read_csv(CSV_PATH)

pilot = df[df["id"].isin(PILOT_IDS)].copy()

# Mantém a ordem definida para o piloto
pilot["order"] = pilot["id"].apply(PILOT_IDS.index)

pilot = (
    pilot
    .sort_values("order")
    .drop(columns=["order"])
)


print(f"\nQuestões selecionadas: {len(pilot)}")


# ============================================================
# Avaliação
# ============================================================

results = []


for _, row in pilot.iterrows():

    question = row["question"]
    answer = row["generated_answer"]
    context = row["retrieved_context"]

    print("\n" + "=" * 70)
    print(f"ID: {row['id']}")
    print(f"Pergunta: {question}")

    print("\nResposta gerada:")
    print(answer)

    print("\nContexto recuperado:")
    print(context)

    print("-" * 70)

    try:

        result = faithfulness_metric.score(
            user_input=question,
            response=answer,
            retrieved_contexts=[context],
        )

        score = result.value

        print(f"\nFaithfulness: {score}")

        # ----------------------------------------------------
        # Diagnóstico do MetricResult
        # ----------------------------------------------------

        print("\nTipo do resultado:")
        print(type(result))

        print("\nAtributos disponíveis:")
        print(dir(result))

        print("\nResultado completo:")
        print(result)

        # ----------------------------------------------------
        # Tenta recuperar informações detalhadas
        # ----------------------------------------------------

        reason = getattr(result, "reason", None)

        if reason is not None:
            print("\nReason:")
            print(reason)

        details = getattr(result, "details", None)

        if details is not None:
            print("\nDetails:")
            print(details)

        statements = getattr(result, "statements", None)

        if statements is not None:
            print("\nStatements:")
            print(statements)

        verdicts = getattr(result, "verdicts", None)

        if verdicts is not None:
            print("\nVerdicts:")
            print(verdicts)

        claims = getattr(result, "claims", None)

        if claims is not None:
            print("\nClaims:")
            print(claims)

        # ----------------------------------------------------
        # Salva resultado básico
        # ----------------------------------------------------

        results.append(
            {
                "id": row["id"],
                "question": question,
                "faithfulness": score,
            }
        )

    except Exception as e:

        print(f"\nERRO: {e}")

        results.append(
            {
                "id": row["id"],
                "question": question,
                "faithfulness": None,
            }
        )


# ============================================================
# Salva resultados
# ============================================================

results_df = pd.DataFrame(results)

results_df.to_csv(
    OUTPUT_PATH,
    index=False
)


# ============================================================
# Resumo
# ============================================================

valid_scores = (
    results_df["faithfulness"]
    .dropna()
)


print("\n" + "=" * 70)
print("RESULTADO DO PILOTO")
print("=" * 70)

print(f"Questões avaliadas: {len(valid_scores)}")

if len(valid_scores) > 0:

    print(
        f"Faithfulness médio: "
        f"{valid_scores.mean():.4f}"
    )

    print(
        f"Faithfulness mínimo: "
        f"{valid_scores.min():.4f}"
    )

    print(
        f"Faithfulness máximo: "
        f"{valid_scores.max():.4f}"
    )


print("\nScores individuais:")

print(
    results_df[
        ["id", "faithfulness"]
    ].to_string(index=False)
)


print("\nArquivo salvo em:")
print(OUTPUT_PATH)