# Corporate RAG Architectures for Helm Tech

## Project Overview

This repository contains the implementation and experimental artefacts for an MBA research project in Software Engineering at USP/ESALQ. It investigates retrieval-augmented generation (RAG) architectures for a fictional corporate knowledge base, **Helm Tech**.

The project indexes corporate-policy documents, retrieves relevant passages with a persistent ChromaDB collection, and produces grounded answers with Gemini. It then compares a conventional RAG baseline with two agent-mediated retrieval designs using a 100-question golden dataset.

## Research Context

The research examines how different levels of agent control affect information retrieval and answer generation for corporate questions. The controlled comparison uses the same knowledge base, embedding model, answer generator, and nominal retrieval size where applicable. The architectures differ in how retrieval is initiated and repeated:

- **C1** is a conventional retrieve-then-generate baseline.
- **C2** lets a Gemini decision agent decide whether to invoke the retrieval tool, with at most one tool call.
- **C3** lets the same type of agent make iterative retrieval decisions, accumulating de-duplicated context over at most three iterations.

The repository also contains query-rewrite and reranking experiments. They are separate exploratory utilities and are not wired into C1, C2, or C3.

## Technologies

The following technologies are directly imported by the project code:

- Python 3 and virtual environments.
- Google Gen AI SDK (`google-genai`) and Gemini models:
  - `gemini-embedding-001` for embeddings;
  - `gemini-3.5-flash-lite` for answer generation and C2/C3 decisions;
  - `gemini-2.5-flash` for the standalone query-rewrite utility.
- ChromaDB, using a persistent local collection at `chroma_db/`.
- RAGAS 0.4.3 for Context Precision, Context Recall, Faithfulness, and Answer Relevancy evaluation.
- OpenAI Python SDK, with `gpt-5-nano` configured as the RAGAS evaluator LLM.
- `sentence-transformers` with `BAAI/bge-reranker-v2-m3` for the standalone reranking utility.
- `pandas`, `openpyxl`, `matplotlib`, `numpy`, and SciPy for datasets, reports, charts, and paired analysis.
- `python-dotenv` for loading environment variables from `.env`.

There is no `requirements.txt`, `pyproject.toml`, or package manifest for the Python environment in the repository. The installation commands below therefore reflect the packages imported by the scripts; they do not claim locked or reproducible package versions.

## Project Structure

```text
app/
  architectures.py             C1/C2/C3 orchestration interfaces
  ingestion/                   Markdown loading and section-aware chunking
  embeddings/                  Gemini embedding client
  retrieval/                   Persistent ChromaDB search
  generation/                  Grounded Gemini answer generation and token capture
  agent/                       Structured JSON decision agent for C2/C3
  tools/                       RAG-tool adapter used by agentic architectures
  rewrite/                     Standalone Gemini query rewrite
  reranking/                   Standalone CrossEncoder reranker
data/
  corpus/                      11 Markdown policy/procedure source documents
  corpus_reference/            Three FAQ reference documents (not indexed by build_index.py)
  evaluation/                  Golden dataset, result CSVs, RAGAS CSVs, and reports
scripts/                       Indexing, testing, evaluation, analysis, and chart scripts
chroma_db/                     Local persistent ChromaDB data (generated/ignored)
reports/figures/               Generated scenario and cross-architecture figures
```

Key entry points include `scripts/build_index.py`, `scripts/evaluate_c1.py`, `scripts/evaluate_c2.py`, `scripts/evaluate_c3.py`, `scripts/evaluate_c1_ragas.py`, `scripts/evaluate_agentic_ragas.py`, and `scripts/generate_experiment_charts.py`.

## Knowledge Base

`data/corpus/` is the corpus indexed by `scripts/build_index.py`. It contains ten policies (`P01` through `P10`) and one access-request procedure (`PR01`), covering home office, leave and working time, benefits, education support, information security, access management, corporate equipment, expenses, travel, performance management, and Helm Service Desk access requests.

The indexer reads every `*.md` file in that directory in sorted order. It splits Markdown at level-two headings and joins sections into chunks smaller than 1,500 characters where possible. Each chunk is embedded with `gemini-embedding-001` and persisted in the ChromaDB collection `helm_tech_knowledge_base`, with document, source, chunk-number, and chunk-ID metadata.

`data/corpus_reference/` contains FAQ documents for HR, IT, and Finance. These files are present as reference material, but the supplied index-building script targets only `data/corpus/`; they are therefore not part of an index rebuilt with that script.

The evaluation source is `data/evaluation/D01 - Dataset de Avaliação RAG – Helm Tech.xlsx`. Its single worksheet has 100 records (`Q001`–`Q100`) and the fields `ID`, `Categoria`, `Nível`, `Pergunta`, `Resposta Esperada`, and `Fonte`.

## Architectures

### Implemented architectures

| ID | Implementation | Retrieval behavior |
|---|---|---|
| C1 | `app.architectures.run_c1` and the original retrieval/generation modules | Always retrieves the top 3 ChromaDB results, then generates one answer from their concatenated content. |
| C2 | `app.architectures.run_c2` | The Gemini agent returns a structured `search` or `answer` decision. It may invoke `RAGTool` once; after retrieval, a final decision is recorded with further search disabled. |
| C3 | `app.architectures.run_c3` | The Gemini agent may issue retrieval queries iteratively for up to 3 iterations. Retrieved chunks are accumulated without duplicate `(document_id, content)` pairs. |

`RAGTool` normalizes the existing retriever output for C2 and C3; it does not create a new index or collection. All three architectures use `TOP_K = 3` by default. Final answer generation is constrained by the prompt to use only supplied context and to return a fixed Portuguese fallback when the information is absent.

### Auxiliary experiments, not integrated architectures

- `app.rewrite.rewrite_query` rewrites a question with `gemini-2.5-flash`. `scripts/generate_rewritten_dataset.py` and `scripts/evaluate_golden_dataset_rewrite.py` support that experiment.
- `app.reranking.reranker` loads `BAAI/bge-reranker-v2-m3`. `scripts/test_reranking.py` is an exploratory test that retrieves ten candidates and retains three after reranking.

Neither component is invoked by `run_c1`, `run_c2`, or `run_c3`.

## Evaluation Methodology

The evaluation scripts read the Excel golden dataset and persist resumable CSV outputs. C1 and C2 calculate retrieval measures directly from expected source IDs and retrieved document IDs:

- **Top-1 accuracy**: the first retrieved source is one of the expected sources.
- **Top-3 accuracy**: at least one expected source is among the retrieved source IDs.
- **Source coverage**: fraction of distinct expected source IDs recovered.
- **Latency**: retrieval, generation, and total latency are recorded separately.

C3 persists retrieved source IDs and contexts; `scripts/generate_experiment_charts.py` derives C3's Top-1, Top-3, and source-coverage values from those fields using the same expected-source criterion used for C2.

The RAGAS scripts evaluate the completed result files with **Context Precision**, **Context Recall**, **Faithfulness**, and **Answer Relevancy**. They configure RAGAS 0.4.3 with `gpt-5-nano` as evaluator and `gemini-embedding-001` for Answer Relevancy embeddings. Per-question scores, timing, errors, and Markdown reports are saved under `data/evaluation/`.

`scripts/evaluate_token_usage.py` is a separate observational run. It captures API-reported final-generation token usage and retrieval/context counts for C1–C3; it explicitly does not run RAGAS or overwrite the official architecture result files.

## Experimental Results

The repository includes completed 100-question result sets for C1, C2, and C3. The table below reports the aggregate values encoded as validation targets in `scripts/generate_experiment_charts.py`, calculated from the final CSVs. C3 retrieval measures are derived by that script as described above.

| Architecture | Top-1 | Top-3 | Source coverage | Mean total latency |
|---|---:|---:|---:|---:|
| C1 | 91.00% | 99.00% | 95.50% | 6.1375 s |
| C2 | 90.00% | 97.00% | 95.00% | 6.4239 s |
| C3 | 87.00% | 97.00% | 97.00% | 4.3208 s |

| Architecture | Context Precision | Context Recall | Faithfulness | Answer Relevancy |
|---|---:|---:|---:|---:|
| C1 | 96.75% | 93.33% | 82.26% | 77.69% |
| C2 | 91.58% | 90.88% | 80.53% | 76.85% |
| C3 | 91.46% | 94.53% | 81.86% | 77.43% |

Available artefacts:

- Recovery and generated-answer outputs: `data/evaluation/golden_dataset_results_c1.csv`, `golden_dataset_results_c2.csv`, and `golden_dataset_results_c3.csv`.
- Final RAGAS inputs/results: `golden_dataset_ragas_c1_v2.csv`, `golden_dataset_ragas_c2.csv`, and `golden_dataset_ragas_c3.csv`. The `c1_v2` file reflects the context-metric repair documented in `golden_dataset_ragas_c1_v2_report.md`.
- Per-question RAGAS reports: `golden_dataset_ragas_c1_report.md`, `golden_dataset_ragas_c2_report.md`, and `golden_dataset_ragas_c3_report.md`.
- Token comparison: `token_usage_comparison_c1_c2_c3.md` and corresponding JSON/CSV files.
- Figures: `reports/figures/experiments/` for C1/C2/C3 comparison and `reports/figures/scenario_1/` for the earlier baseline charts.
- Paired Top-1 analysis: `paired_top1_mcnemar.csv` and the `paired_disagreements_*.csv` files.

The presence of exploratory rewrite, reranking, pilot, and test artefacts should not be interpreted as completed C1/C2/C3 architecture variants.

## Installation and Setup

### Prerequisites

- The repository-local virtual environments use Python 3.12; use a compatible Python 3 interpreter.
- A Google API key is required for indexing, retrieval, generation, rewriting, and agent decisions.
- An OpenAI API key is additionally required only for the RAGAS scripts.

Create and activate an isolated environment from the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install chromadb google-genai python-dotenv pandas openpyxl matplotlib numpy scipy sentence-transformers ragas openai
```

Create a local `.env` file with the variables consumed by the code. Do not commit this file; it is ignored by Git.

```dotenv
GOOGLE_API_KEY=your_google_api_key
OPENAI_API_KEY=your_openai_api_key
```

`OPENAI_API_KEY` can be omitted when running only indexing, retrieval, generation, C1/C2/C3 evaluation, or the non-RAGAS utilities.

> The RAGAS scripts currently define `BASE_DIR` as an absolute path matching this repository's checked-in location (`/home/helen-abdala/rag-corporate-knowledge-base/data/evaluation`). If you clone the repository elsewhere, adjust that constant before running those scripts. This README does not alter the implementation.

## Execution Guide

Run all commands from the repository root with the virtual environment active.

### Build or inspect the vector index

```bash
python -m scripts.build_index
python -m scripts.check_index
```

`build_index.py` deletes and recreates the `helm_tech_knowledge_base` collection before indexing the Markdown corpus. Do not run it if the existing local collection must be preserved. `build_index_single.py` is a separate one-document smoke-test indexer for `data/corpus/P01.md` and has the same collection-replacement behavior.

### Interactively test retrieval and generation

```bash
python -m scripts.test_retrieval
python -m scripts.test_generation
```

Both scripts use `top_k=3`. Enter `sair` to leave their interactive loops.

### Run the architecture evaluations

```bash
python -m scripts.evaluate_c1
python -m scripts.evaluate_c2
python -m scripts.evaluate_c3
```

These commands process the complete Excel dataset by default and write their respective CSV files under `data/evaluation/`. C2 and C3 save after each question and skip completed rows on later runs. C1 also writes its final CSV to `data/evaluation/golden_dataset_results_c1.csv`.

For a limited manual comparison of the eight hard-coded question IDs, run:

```bash
python -m scripts.manual_test_c2_c3
```

Run the offline control-flow tests without calling external APIs:

```bash
python -m unittest scripts.test_c2_c3 scripts.test_evaluate_agentic scripts.test_repair_ragas_c1_contexts
```

### Run RAGAS evaluations

First produce or retain the corresponding architecture result file, then run:

```bash
python -m scripts.evaluate_c1_ragas
python -m scripts.evaluate_agentic_ragas C2
python -m scripts.evaluate_agentic_ragas C3
```

These scripts require both API keys and write CSV plus Markdown reports under `data/evaluation/`. The C1 context-repair script is a specialized maintenance operation for an existing 100-question RAGAS output, not a normal evaluation step:

```bash
python -m scripts.repair_ragas_c1_contexts
```

### Generate derived artefacts

```bash
python -m scripts.evaluate_token_usage
python -m scripts.generate_experiment_charts
python -m scripts.paired_top1_analysis
```

The token-usage script accepts real options for a subset, for example:

```bash
python -m scripts.evaluate_token_usage --max-questions 10 --architectures C1 C2 C3
```

The chart script requires the three final recovery result files and the three final RAGAS files named in its source. It writes PNGs to `reports/figures/experiments/`. The paired-analysis script writes the paired McNemar summary and disagreement CSVs at the repository root.

### Run the separate rewrite experiment

```bash
python -m scripts.generate_rewritten_dataset
python -m scripts.evaluate_golden_dataset_rewrite
```

The first command writes rewritten questions to `data/evaluation/golden_dataset_rewritten.csv`; the second evaluates retrieval for that output and writes `golden_dataset_rewrite_results.csv`. These scripts are not part of the C1/C2/C3 runner pipeline.

## Repository Organization

- Source code is grouped by RAG responsibility under `app/`; experimental entry points and diagnostic scripts live under `scripts/`.
- Persistent/generated runtime state lives in `chroma_db/` and is ignored by Git.
- Canonical source documents remain in `data/corpus/`; reference FAQ documents are kept separately in `data/corpus_reference/`.
- Evaluation inputs and outputs remain co-located under `data/evaluation/`. Result files use the `golden_dataset_results_<architecture>.csv` and `golden_dataset_ragas_<architecture>.csv` naming convention.
- Charts are generated into `reports/figures/scenario_1/` or `reports/figures/experiments/` according to the script that produced them.
- `.env` holds credentials locally and must never be committed or copied into reports.
