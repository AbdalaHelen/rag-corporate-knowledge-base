"""Testes unitários sem rede para os controles de fluxo de C2 e C3.

Execute com: .venv/bin/python -m unittest scripts.test_c2_c3
"""

import unittest

from app.architectures import run_c2, run_c3


class ScriptedAgent:
    def __init__(self, decisions):
        self.decisions = list(decisions)
        self.calls = []

    def decide(self, question, contexts, can_search, architecture):
        self.calls.append(
            {
                "question": question,
                "contexts": list(contexts),
                "can_search": can_search,
                "architecture": architecture,
            }
        )
        return self.decisions.pop(0)


class FakeRAGTool:
    def __init__(self, results):
        self.results = list(results)
        self.queries = []

    def __call__(self, query):
        self.queries.append(query)
        return self.results.pop(0)


def tool_result(*documents):
    return {
        "documents": [
            {"document_id": document_id, "content": content, "metadata": {}}
            for document_id, content in documents
        ],
        "document_count": len(documents),
        "latency": 0.01,
    }


def fake_answer(question, context):
    return f"answer::{question}::{context}"


class C2Tests(unittest.TestCase):
    def test_simple_question_can_skip_tool(self):
        agent = ScriptedAgent([{"action": "answer", "query": "", "reason": "Saudação."}])
        tool = FakeRAGTool([])

        result = run_c2("Olá", agent=agent, rag_tool=tool, answer_generator=fake_answer)

        self.assertEqual(result["tool_call_count"], 0)
        self.assertEqual(result["retrieved_contexts"], [])
        self.assertEqual(result["decisions"][0]["action"], "answer")

    def test_retrieval_returns_context_to_agent_before_final_answer(self):
        agent = ScriptedAgent([
            {"action": "search", "query": "política de férias", "reason": "Fato corporativo."},
            {"action": "answer", "query": "", "reason": "Contexto suficiente."},
        ])
        tool = FakeRAGTool([tool_result(("P02", "Férias devem ser solicitadas."))])

        result = run_c2("Como solicito férias?", agent=agent, rag_tool=tool, answer_generator=fake_answer)

        # Decisão inicial -> uma busca -> decisão final com busca bloqueada.
        self.assertEqual(len(agent.calls), 2)
        self.assertEqual(agent.calls[0]["contexts"], [])
        self.assertTrue(agent.calls[0]["can_search"])
        self.assertEqual(agent.calls[1]["contexts"], [{
            "document_id": "P02",
            "content": "Férias devem ser solicitadas.",
            "metadata": {},
        }])
        self.assertFalse(agent.calls[1]["can_search"])
        self.assertEqual(tool.queries, ["política de férias"])
        self.assertEqual(result["tool_call_count"], 1)
        self.assertEqual(result["iterations"], 1)
        self.assertEqual(result["tool_calls"][0]["document_count"], 1)
        self.assertEqual([decision["action"] for decision in result["decisions"]], ["search", "answer"])

    def test_second_search_request_is_recorded_but_not_executed(self):
        agent = ScriptedAgent([
            {"action": "search", "query": "política de férias", "reason": "Fato corporativo."},
            {"action": "search", "query": "nova consulta", "reason": "Solicitação indevida."},
        ])
        tool = FakeRAGTool([tool_result(("P02", "Férias devem ser solicitadas."))])

        result = run_c2("Como solicito férias?", agent=agent, rag_tool=tool, answer_generator=fake_answer)

        self.assertEqual(tool.queries, ["política de férias"])
        self.assertEqual(result["tool_call_count"], 1)
        self.assertEqual(result["decisions"][-1]["action"], "search")
        self.assertFalse(agent.calls[-1]["can_search"])


class C3Tests(unittest.TestCase):
    def test_ends_after_first_retrieval_when_context_is_sufficient(self):
        agent = ScriptedAgent([
            {"action": "search", "query": "reembolso", "reason": "Consultar política."},
            {"action": "answer", "query": "", "reason": "Contexto suficiente."},
        ])
        tool = FakeRAGTool([tool_result(("P08", "Reembolso aprovado."))])

        result = run_c3("Como funciona reembolso?", agent=agent, rag_tool=tool, answer_generator=fake_answer)

        self.assertEqual(result["tool_call_count"], 1)
        self.assertEqual(result["iterations"], 1)
        self.assertEqual(len(agent.calls), 2)

    def test_accumulates_context_and_can_make_second_search(self):
        agent = ScriptedAgent([
            {"action": "search", "query": "benefícios", "reason": "Primeira fonte."},
            {"action": "search", "query": "reembolso", "reason": "Falta segunda fonte."},
            {"action": "answer", "query": "", "reason": "Contexto suficiente."},
        ])
        tool = FakeRAGTool([
            tool_result(("P03", "Benefício A.")),
            tool_result(("P08", "Reembolso B."), ("P03", "Benefício A.")),
        ])

        result = run_c3("Compare benefício e reembolso", agent=agent, rag_tool=tool, answer_generator=fake_answer)

        self.assertEqual(result["tool_call_count"], 2)
        self.assertEqual(tool.queries, ["benefícios", "reembolso"])
        self.assertEqual([item["document_id"] for item in result["retrieved_contexts"]], ["P03", "P08"])
        self.assertIn("Benefício A.", agent.calls[2]["contexts"][0]["content"])

    def test_stops_at_max_iterations_even_when_agent_keeps_searching(self):
        agent = ScriptedAgent([
            {"action": "search", "query": "a", "reason": "x"},
            {"action": "search", "query": "b", "reason": "x"},
            {"action": "search", "query": "c", "reason": "x"},
            {"action": "search", "query": "d", "reason": "x"},
        ])
        tool = FakeRAGTool([
            tool_result(("P01", "a")), tool_result(("P02", "b")), tool_result(("P03", "c")),
        ])

        result = run_c3("Pergunta sem resposta", max_iterations=3, agent=agent, rag_tool=tool, answer_generator=fake_answer)

        self.assertEqual(result["tool_call_count"], 3)
        self.assertEqual(tool.queries, ["a", "b", "c"])
        self.assertFalse(agent.calls[-1]["can_search"])
        self.assertEqual(result["answer"].split("::")[0], "answer")


if __name__ == "__main__":
    unittest.main()
