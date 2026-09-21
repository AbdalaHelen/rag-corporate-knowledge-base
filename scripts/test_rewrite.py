from app.rewrite.rewrite import rewrite_query


def main():
    print("=" * 80)
    print("TESTE — QUERY REWRITE")
    print("=" * 80)

    while True:
        print()

        question = input("Pergunta (ou 'sair'): ")

        if question.lower() == "sair":
            break

        rewritten = rewrite_query(question)

        print()
        print("-" * 80)
        print("PERGUNTA ORIGINAL")
        print("-" * 80)
        print(question)

        print()
        print("-" * 80)
        print("PERGUNTA REFORMULADA")
        print("-" * 80)
        print(rewritten)


if __name__ == "__main__":
    main()