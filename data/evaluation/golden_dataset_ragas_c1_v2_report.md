# Correção RAGAS C1 — Contextos Individuais

- Questões únicas: 100
- Avaliador: `gpt-5-nano`
- Embedding configurado: `gemini-embedding-001`
- RAGAS: `0.4.3`
- Método: chamadas diretas `metric.score(...)` para Context Precision e Context Recall.
- Reconstrução: correspondência literal dos chunks já persistidos no ChromaDB; `collection.query()` não foi chamado.
- Contextos por questão: mínimo=3, máximo=3, média=3.00.
- Média Context Precision anterior: 0.990000
- Média Context Precision nova: 0.983333
- Média Context Recall anterior: 0.933333
- Média Context Recall nova: 0.933333
- Questões não reconstruídas exatamente: nenhuma (100/100 tiveram uma única decomposição literal).
- Execução: 2026-09-14T23:15:29.968272+00:00
