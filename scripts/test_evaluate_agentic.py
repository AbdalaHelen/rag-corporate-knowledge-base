"""Testes locais da serialização e retomada dos executores C2/C3."""

import csv
import json
import tempfile
import unittest
from pathlib import Path

from scripts.evaluate_agentic import build_result_row, is_complete, load_previous_results, save_results


SOURCE_ROW = {
    "ID": "Q001",
    "Categoria": "RH",
    "Nível": "Básico",
    "Pergunta": "Pergunta?",
    "Resposta Esperada": "Resposta esperada.",
    "Fonte": "P01,P02",
}


class EvaluateAgenticTests(unittest.TestCase):
    def test_structured_fields_are_valid_json_and_sources_are_preserved(self):
        result = {
            "answer": "Resposta.",
            "retrieved_contexts": [
                {"document_id": "P01", "content": "A", "metadata": {}},
                {"document_id": "P01", "content": "B", "metadata": {}},
            ],
            "tool_calls": [{"iteration": 1, "query": "consulta"}],
            "decisions": [{"iteration": 0, "action": "search"}],
            "tool_call_count": 1,
            "iterations": 1,
            "latency_retrieval": 0.1,
            "latency_generation": 0.2,
            "latency_total": 0.3,
        }

        row = build_result_row(SOURCE_ROW, result, error="")

        self.assertEqual(row["expected_sources"], "P01, P02")
        self.assertEqual(row["top1_document"], "P01")
        self.assertEqual(row["top3_documents"], "P01")
        self.assertEqual(row["retrieved_document_count"], 2)
        self.assertEqual(json.loads(row["retrieved_source_ids"]), ["P01"])
        self.assertEqual(json.loads(row["retrieved_contexts"])[1]["content"], "B")
        self.assertEqual(json.loads(row["tool_calls"])[0]["query"], "consulta")

    def test_error_rows_are_not_complete_and_can_be_replaced(self):
        with tempfile.TemporaryDirectory() as directory:
            output_file = Path(directory) / "results.csv"
            error_row = build_result_row(SOURCE_ROW, None, error="rate limit")
            save_results(output_file, {"Q001": error_row})
            stored = load_previous_results(output_file)
            self.assertFalse(is_complete(stored["Q001"]))

            completed_row = build_result_row(SOURCE_ROW, {"answer": "ok"}, error="")
            save_results(output_file, {"Q001": completed_row})
            with output_file.open(encoding="utf-8-sig", newline="") as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(len(rows), 1)
            self.assertTrue(is_complete(rows[0]))


if __name__ == "__main__":
    unittest.main()
