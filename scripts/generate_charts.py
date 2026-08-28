from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# ==================================================
# CONFIGURAÇÃO
# ==================================================

INPUT_FILE = (
    "data/evaluation/golden_dataset_results.csv"
)

OUTPUT_DIR = (
    "reports/figures/scenario_1"
)

# Roxo utilizado nos gráficos
PURPLE = "#A88DDA"


Path(OUTPUT_DIR).mkdir(
    parents=True,
    exist_ok=True
)


# ==================================================
# CARREGA CSV
# ==================================================

df = pd.read_csv(
    INPUT_FILE
)


# ==================================================
# MÉTRICAS GERAIS
# ==================================================

top1_accuracy = (
    df["top1_correct"].mean()
    * 100
)

top3_accuracy = (
    df["top3_correct"].mean()
    * 100
)

average_latency = (
    df["latency_seconds"].mean()
)


# ==================================================
# GRÁFICO 1
# ACCURACY GERAL
# ==================================================

plt.figure(
    figsize=(8, 5)
)

bars = plt.bar(
    [
        "Top-1",
        "Top-3"
    ],
    [
        top1_accuracy,
        top3_accuracy
    ],
    color=PURPLE
)

plt.ylim(
    0,
    100
)

plt.ylabel(
    "Acurácia (%)"
)

for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x()
        + bar.get_width() / 2,
        height + 1,
        f"{height:.1f}%",
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_DIR}/accuracy_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==================================================
# GRÁFICO 2
# ACCURACY POR CATEGORIA
# ==================================================

category_accuracy = (
    df
    .groupby("category")["top1_correct"]
    .mean()
    * 100
)

category_labels = {
    "RH": "RH",
    "TI": "TI",
    "Financeiro": "Financeiro",
    "Multi-documento": "Multi-documento"
}

category_accuracy.index = [
    category_labels.get(
        category,
        category
    )
    for category in category_accuracy.index
]

plt.figure(
    figsize=(8, 5)
)

bars = plt.bar(
    category_accuracy.index,
    category_accuracy.values,
    color=PURPLE
)

plt.ylim(
    0,
    100
)

plt.ylabel(
    "Acurácia Top-1 (%)"
)

for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x()
        + bar.get_width() / 2,
        height + 1,
        f"{height:.1f}%",
        ha="center"
    )

plt.xticks(
    rotation=15
)

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_DIR}/accuracy_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==================================================
# GRÁFICO 3
# ACCURACY POR NÍVEL
# ==================================================

level_accuracy = (
    df
    .groupby("level")["top1_correct"]
    .mean()
    * 100
)

level_order = [
    "N1",
    "N2",
    "N3"
]

level_accuracy = (
    level_accuracy
    .reindex(level_order)
)

plt.figure(
    figsize=(8, 5)
)

bars = plt.bar(
    level_accuracy.index,
    level_accuracy.values,
    color=PURPLE
)

plt.ylim(
    0,
    100
)

plt.xlabel(
    "Nível de dificuldade"
)

plt.ylabel(
    "Acurácia Top-1 (%)"
)

for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x()
        + bar.get_width() / 2,
        height + 1,
        f"{height:.1f}%",
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_DIR}/accuracy_by_level.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==================================================
# GRÁFICO 4
# ACERTOS X ERROS
# ==================================================

hits = (
    df["top1_correct"]
    .sum()
)

errors = (
    len(df)
    - hits
)

plt.figure(
    figsize=(6, 6)
)

plt.pie(
    [
        hits,
        errors
    ],
    labels=[
        "Acertos",
        "Erros"
    ],
    autopct="%1.1f%%",
    colors=[
        PURPLE,
        "#D9CCF5"
    ]
)

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_DIR}/error_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==================================================
# GRÁFICO 5
# COBERTURA DAS FONTES POR CATEGORIA
# ==================================================

coverage_by_category = (
    df
    .groupby("category")["source_coverage"]
    .mean()
    * 100
)

coverage_by_category.index = [
    category_labels.get(
        category,
        category
    )
    for category in coverage_by_category.index
]

plt.figure(
    figsize=(8, 5)
)

bars = plt.bar(
    coverage_by_category.index,
    coverage_by_category.values,
    color=PURPLE
)

plt.ylim(
    0,
    100
)

plt.ylabel(
    "Cobertura das fontes (%)"
)

for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x()
        + bar.get_width() / 2,
        height + 1,
        f"{height:.1f}%",
        ha="center"
    )

plt.xticks(
    rotation=15
)

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_DIR}/source_coverage_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==================================================
# RESUMO
# ==================================================

print()

print(
    "=" * 80
)

print(
    "GRÁFICOS GERADOS"
)

print(
    "=" * 80
)

print(
    f"Top-1: {top1_accuracy:.2f}%"
)

print(
    f"Top-3: {top3_accuracy:.2f}%"
)

print(
    f"Latência média: "
    f"{average_latency:.3f}s"
)

print()

print(
    f"Arquivos salvos em: "
    f"{OUTPUT_DIR}"
)