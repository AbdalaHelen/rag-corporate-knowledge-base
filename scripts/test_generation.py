from app.retrieval.retrieval import search
from app.generation.generation import generate_answer


while True:

    print()

    question = input(
        "Pergunta (ou 'sair'): "
    )

    if question.lower() == "sair":
        break

    retrieval_result = search(
        question,
        top_k=3
    )

    context = "\n\n".join(
        retrieval_result["documents"][0]
    )

    answer = generate_answer(
        question=question,
        context=context
    )

    print()
    print("=" * 80)
    print("RESPOSTA")
    print("=" * 80)
    print(answer)