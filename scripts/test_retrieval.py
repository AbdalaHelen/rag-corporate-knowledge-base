from app.retrieval.retrieval import (
    search
)

while True:

    print()
    question = input("Pergunta (ou 'sair'): ")

    if question.lower() == "sair":
        break

    result = search(
        question,
        top_k=3
    )

    print()
    print("=" * 80)
    print("RESULTADOS")
    print("=" * 80)

    for i, doc in enumerate(
        result["documents"][0]
    ):

        print()
        print("-" * 80)
        print(f"TOP {i+1}")
        print("-" * 80)

        print(doc)