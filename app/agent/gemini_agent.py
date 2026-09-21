"""Decisor Gemini para os fluxos C2 e C3, sem frameworks de agentes."""

from __future__ import annotations

import json
import os
from typing import Any

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Deve permanecer alinhado ao modelo definido em app/generation/generation.py.
DEFAULT_MODEL_NAME = "gemini-3.5-flash-lite"

load_dotenv()


class GeminiAgent:
    """Escolhe entre responder ou consultar a RAG Tool via JSON estruturado."""

    def __init__(self, model_name: str = DEFAULT_MODEL_NAME) -> None:
        self.model_name = model_name
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    def decide(
        self,
        question: str,
        contexts: list[dict[str, Any]],
        can_search: bool,
        architecture: str,
    ) -> dict[str, str]:
        context = _format_context(contexts)
        search_instruction = (
            "Você pode chamar a RAG Tool." if can_search else "Você não pode mais chamar a RAG Tool."
        )
        prompt = f"""
Você é o agente corporativo da Helm Tech. A base recuperada é a única fonte
para fatos corporativos. Não invente informações nem use conhecimento externo.

{search_instruction}

Decida somente a partir da PERGUNTA e do CONTEXTO. Escolha "search" se ainda
precisar consultar a base; escolha "answer" se o contexto basta, se a pergunta
não exige fato corporativo, ou se não há mais buscas permitidas. Não faça buscas
desnecessárias. Em C3, se faltar informação, uma nova query deve buscar a parte
ausente. Em C2 há no máximo uma busca.

ARQUITETURA: {architecture}
PERGUNTA: {question}
CONTEXTO RECUPERADO:
{context or "(nenhum)"}

Retorne JSON com as chaves: action ("search" ou "answer"), query (string;
preencha somente para search) e reason (string curta, sem alegar fatos fora do
contexto).
"""
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0,
            ),
        )
        decision = _parse_decision(response.text)
        return decision


def _format_context(contexts: list[dict[str, Any]]) -> str:
    return "\n\n".join(
        f"[Documento {document['document_id']}]\n{document['content']}"
        for document in contexts
    )


def _parse_decision(raw: str) -> dict[str, str]:
    try:
        value = json.loads(raw)
    except (TypeError, json.JSONDecodeError) as error:
        raise ValueError(f"Decisão do agente não é JSON válido: {raw!r}") from error

    action = str(value.get("action", "")).lower().strip()
    if action not in {"search", "answer"}:
        raise ValueError(f"Ação do agente inválida: {action!r}")

    return {
        "action": action,
        "query": str(value.get("query", "")).strip(),
        "reason": str(value.get("reason", "")).strip(),
    }
