# C3 — Avaliação RAGAS

## Configuração

- **Arquitetura:** `C3`
- **Evaluator:** `gpt-5-nano`
- **Embedding:** `gemini-embedding-001`
- **Ragas:** `0.4.3`
- **Dataset:** `Golden Dataset v1.0`
- **Métricas:** Context Precision, Context Recall, Faithfulness, Answer Relevancy

---

# Q045

## Pergunta

Recebi um e-mail solicitando minha senha corporativa. Posso informar?

## Resposta gerada

Não encontrei essa informação na base de conhecimento.

## Contextos recuperados

---

## Métricas

| Métrica | Score | Tempo |
|---|---:|---:|
| Context Precision | ERRO | 0.00s |
| Context Recall | ERRO | 0.00s |
| Faithfulness | ERRO | 0.00s |
| Answer Relevancy | 0.5750 | 68.94s |

## Justificativas do evaluator

### Context Precision

ERRO: ValueError: retrieved_contexts cannot be empty

### Context Recall

ERRO: ValueError: retrieved_contexts cannot be empty

### Faithfulness

ERRO: ValueError: retrieved_contexts is missing. Please add retrieved_contexts to the test sample.

### Answer Relevancy

_Nenhuma justificativa retornada pelo Ragas._

---

