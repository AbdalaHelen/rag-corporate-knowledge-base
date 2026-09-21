"""Interfaces compatíveis para as arquiteturas C1, C2 e C3.

C1 é exposta aqui apenas como adaptador de resultado; seus módulos originais
de geração e recuperação não são alterados.
"""

from __future__ import annotations

import time
from typing import Any, Callable

from app.agent.gemini_agent import DEFAULT_MODEL_NAME, GeminiAgent
from app.generation.generation import generate_answer
from app.tools.rag_tool import RAGTool

TOP_K = 3
MAX_TOOL_CALLS = 1
MAX_ITERATIONS = 3


def run_c1(question: str, top_k: int = TOP_K) -> dict[str, Any]:
    """Adaptador C1 de leitura, mantendo o comportamento existente."""
    tool = RAGTool(top_k=top_k)
    started = time.perf_counter()
    tool_result = tool(question)
    contexts = tool_result["documents"]
    generation_started = time.perf_counter()
    answer = generate_answer(question, _context_text(contexts))
    generation_latency = time.perf_counter() - generation_started
    return _result(
        question, answer, contexts, [], 1, tool_result["latency"], generation_latency,
        time.perf_counter() - started,
    )


def run_c2(
    question: str,
    *,
    top_k: int = TOP_K,
    max_tool_calls: int = MAX_TOOL_CALLS,
    model_name: str = DEFAULT_MODEL_NAME,
    rag_tool: Callable[[str], dict[str, Any]] | None = None,
    agent: Any | None = None,
    answer_generator: Callable[[str, str], str] = generate_answer,
) -> dict[str, Any]:
    """C2: agente decide e pode usar a RAG Tool uma única vez."""
    if max_tool_calls < 0:
        raise ValueError("max_tool_calls deve ser maior ou igual a zero")
    tool = rag_tool or RAGTool(top_k=top_k)
    decision_agent = agent or GeminiAgent(model_name=model_name)
    started = time.perf_counter()
    contexts: list[dict[str, Any]] = []
    tool_calls: list[dict[str, Any]] = []
    decisions: list[dict[str, Any]] = []

    decision = decision_agent.decide(question, contexts, max_tool_calls > 0, "C2")
    decisions.append(_decision_log(0, decision))
    if decision["action"] == "search" and max_tool_calls > 0:
        call = _call_tool(tool, question, 1, decision)
        tool_calls.append(call)
        contexts = _accumulate(contexts, call["documents"])
        # C2 retorna o contexto ao Agent uma única vez. A segunda decisão é
        # registrada, mas nenhuma nova busca é permitida nesta arquitetura.
        final_decision = decision_agent.decide(question, contexts, False, "C2")
        decisions.append(_decision_log(1, final_decision))

    return _generate_result(question, contexts, tool_calls, decisions, started, answer_generator)


def run_c3(
    question: str,
    *,
    top_k: int = TOP_K,
    max_iterations: int = MAX_ITERATIONS,
    model_name: str = DEFAULT_MODEL_NAME,
    rag_tool: Callable[[str], dict[str, Any]] | None = None,
    agent: Any | None = None,
    answer_generator: Callable[[str, str], str] = generate_answer,
) -> dict[str, Any]:
    """C3: agente faz buscas iterativas, acumulando o contexto sem duplicatas."""
    if max_iterations < 0:
        raise ValueError("max_iterations deve ser maior ou igual a zero")
    tool = rag_tool or RAGTool(top_k=top_k)
    decision_agent = agent or GeminiAgent(model_name=model_name)
    started = time.perf_counter()
    contexts: list[dict[str, Any]] = []
    tool_calls: list[dict[str, Any]] = []
    decisions: list[dict[str, Any]] = []

    for iteration in range(1, max_iterations + 1):
        decision = decision_agent.decide(question, contexts, True, "C3")
        decisions.append(_decision_log(iteration - 1, decision))
        if decision["action"] != "search":
            break
        call = _call_tool(tool, question, iteration, decision)
        tool_calls.append(call)
        contexts = _accumulate(contexts, call["documents"])
    else:
        # Registra a avaliação após a última recuperação, mas bloqueia nova busca.
        decision = decision_agent.decide(question, contexts, False, "C3")
        decisions.append(_decision_log(max_iterations, decision))

    return _generate_result(question, contexts, tool_calls, decisions, started, answer_generator)


def _call_tool(tool: Callable[[str], dict[str, Any]], question: str, iteration: int, decision: dict[str, str]) -> dict[str, Any]:
    query = decision["query"] or question
    result = tool(query)
    return {
        "iteration": iteration,
        "original_query": question,
        "query": query,
        "decision": decision["action"],
        "decision_reason": decision.get("reason", ""),
        "documents": result["documents"],
        "document_count": result["document_count"],
        "latency": result["latency"],
    }


def _accumulate(current: list[dict[str, Any]], new: list[dict[str, Any]]) -> list[dict[str, Any]]:
    known = {(item["document_id"], item["content"]) for item in current}
    return current + [item for item in new if (item["document_id"], item["content"]) not in known]


def _context_text(contexts: list[dict[str, Any]]) -> str:
    return "\n\n".join(item["content"] for item in contexts)


def _decision_log(iteration: int, decision: dict[str, str]) -> dict[str, Any]:
    return {"iteration": iteration, **decision}


def _generate_result(question: str, contexts: list[dict[str, Any]], tool_calls: list[dict[str, Any]], decisions: list[dict[str, Any]], started: float, answer_generator: Callable[[str, str], str]) -> dict[str, Any]:
    generation_started = time.perf_counter()
    answer = answer_generator(question, _context_text(contexts))
    generation_latency = time.perf_counter() - generation_started
    retrieval_latency = sum(call["latency"] for call in tool_calls)
    return _result(question, answer, contexts, tool_calls, len(tool_calls), retrieval_latency, generation_latency, time.perf_counter() - started, decisions)


def _result(question: str, answer: str, contexts: list[dict[str, Any]], tool_calls: list[dict[str, Any]], iterations: int, retrieval_latency: float, generation_latency: float, total_latency: float, decisions: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    return {
        "question": question,
        "answer": answer,
        "retrieved_contexts": contexts,
        "tool_calls": tool_calls,
        "decisions": decisions or [],
        "tool_call_count": len(tool_calls),
        "iterations": iterations,
        "latency_retrieval": retrieval_latency,
        "latency_generation": generation_latency,
        "latency_total": total_latency,
    }
