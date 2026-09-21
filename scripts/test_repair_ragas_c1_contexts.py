"""Valida a reconstrução literal de contexts sem API nem retrieval."""

import unittest

from scripts.repair_ragas_c1_contexts import (
    C1_RESULTS_FILE,
    load_chunks,
    read_final_rows,
    reconstruct_contexts,
)


class RepairContextsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read_final_rows(C1_RESULTS_FILE)
        cls.chunks = load_chunks()

    def test_all_c1_contexts_have_one_exact_decomposition(self):
        self.assertEqual(len(self.rows), 100)
        for row in self.rows.values():
            reconstructed = reconstruct_contexts(row, self.chunks)
            self.assertEqual("\n\n".join(chunk.content for chunk in reconstructed), row["retrieved_context"])
            self.assertLessEqual(len(reconstructed), 3)

    def test_required_multi_and_single_source_examples(self):
        q041 = reconstruct_contexts(self.rows["Q041"], self.chunks)
        q005 = reconstruct_contexts(self.rows["Q005"], self.chunks)
        self.assertEqual(self.rows["Q041"]["expected_sources"], "P05, P06")
        self.assertEqual([chunk.chunk_id for chunk in q041], ["P05_003", "P06_004", "P06_003"])
        self.assertEqual(self.rows["Q005"]["top3_documents"], "P02")
        self.assertEqual([chunk.chunk_id for chunk in q005], ["P02_002", "P02_001", "P02_000"])
        self.assertTrue(all(chunk.document_id == "P02" for chunk in q005))


if __name__ == "__main__":
    unittest.main()
