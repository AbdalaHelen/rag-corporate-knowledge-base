"""Executa C3 sobre o Golden Dataset oficial e salva resultados retomáveis."""

import sys
from pathlib import Path

# Permite tanto ``python -m scripts.evaluate_c3`` quanto execução direta.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.agent.gemini_agent import DEFAULT_MODEL_NAME
from app.architectures import MAX_ITERATIONS, TOP_K, run_c3
from scripts.evaluate_agentic import run_experiment

OUTPUT_FILE = Path("data/evaluation/golden_dataset_results_c3.csv")
METADATA_FILE = Path("data/evaluation/golden_dataset_results_c3.metadata.json")
MAX_QUESTIONS = None
DELAY_SECONDS = 2
MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 10


def main() -> None:
    run_experiment(
        architecture="C3",
        runner=run_c3,
        output_file=OUTPUT_FILE,
        metadata_file=METADATA_FILE,
        model_name=DEFAULT_MODEL_NAME,
        top_k=TOP_K,
        limit_name="max_iterations",
        limit_value=MAX_ITERATIONS,
        max_questions=MAX_QUESTIONS,
        delay_seconds=DELAY_SECONDS,
        max_retries=MAX_RETRIES,
        retry_delay_seconds=RETRY_DELAY_SECONDS,
    )


if __name__ == "__main__":
    main()
