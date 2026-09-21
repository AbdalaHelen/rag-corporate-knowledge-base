"""Executa as oito perguntas de validação manual para C2 e C3.

Não grava nem modifica o Golden Dataset. Execute somente quando as credenciais
Gemini estiverem disponíveis:
    .venv/bin/python scripts/manual_test_c2_c3.py
"""

import json
import sys
import time
from pathlib import Path

import pandas as pd

# Permite executar o script diretamente a partir da raiz do projeto.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.architectures import run_c2, run_c3

DATASET = Path("data/evaluation/D01 - Dataset de Avaliação RAG – Helm Tech.xlsx")
QUESTION_IDS = ["Q001", "Q002", "Q003", "Q070", "Q090", "Q092", "Q096", "Q100"]
# Cada execução pode fazer várias chamadas Gemini (decisão, recuperação e
# geração). O intervalo evita ultrapassar o limite gratuito de 15 RPM.
DELAY_SECONDS = 20


def print_result(architecture, question_id, result):
    print(f"\n{'=' * 80}\n{architecture} | {question_id}\n{'=' * 80}")
    print("Resposta:", result["answer"])
    print("Documentos:", [item["document_id"] for item in result["retrieved_contexts"]])
    print("Queries da ferramenta:", [call["query"] for call in result["tool_calls"]])
    print("Chamadas:", result["tool_call_count"])
    print("Iterações:", result["iterations"])
    print("Latências:", json.dumps({
        key: round(result[key], 3)
        for key in ("latency_retrieval", "latency_generation", "latency_total")
    }, ensure_ascii=False))


def main():
    dataframe = pd.read_excel(DATASET)
    questions = dataframe[dataframe["ID"].isin(QUESTION_IDS)].copy()
    questions["_order"] = questions["ID"].map({key: value for value, key in enumerate(QUESTION_IDS)})
    questions = questions.sort_values("_order")
    for _, row in questions.iterrows():
        for architecture, runner in (("C2", run_c2), ("C3", run_c3)):
            try:
                print_result(architecture, row["ID"], runner(row["Pergunta"]))
            except Exception as error:
                print(f"\n{architecture} | {row['ID']} | ERRO: {error}")
            time.sleep(DELAY_SECONDS)


if __name__ == "__main__":
    main()
