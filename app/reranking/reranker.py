from sentence_transformers import CrossEncoder


MODEL_NAME = "BAAI/bge-reranker-v2-m3"

reranker = CrossEncoder(MODEL_NAME)


def rerank(query: str, documents: list[str]) -> list[tuple[str, float]]:
    """
    Reordena documentos de acordo com a relevância
    em relação à consulta.

    Retorna uma lista de tuplas:
        (documento, score)
    """

    pairs = [
        (query, document)
        for document in documents
    ]

    scores = reranker.predict(pairs)

    ranked_documents = sorted(
        zip(documents, scores),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_documents