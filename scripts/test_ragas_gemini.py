import os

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


# ============================================================
# Métrica
# ============================================================

faithfulness_metric = Faithfulness(
    llm=evaluator_llm
)


# ============================================================
# Avaliação
# ============================================================

result = faithfulness_metric.score(
    user_input="Como solicitar férias?",

    response=(
        "As férias devem ser solicitadas pelo sistema corporativo."
    ),

    retrieved_contexts=[
        (
            "As solicitações de férias devem ser realizadas "
            "pelo sistema corporativo com antecedência mínima "
            "de 30 dias."
        )
    ]
)


# ============================================================
# Resultado
# ============================================================

print("\nResultado:")
print(result)

print("\nScore:")
print(result.value)