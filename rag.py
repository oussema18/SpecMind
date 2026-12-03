
from src.retrieval.retriever import retrieve
from src.generation.context_builder import build_context
from src.generation.generator import generate_answer


def answer_question(query: str, top_k: int = 5) -> dict:

    if not query.strip():
        raise ValueError("Question cannot be empty")

    # 1. Retrieval
    products = retrieve(query, top_k)

    if not products:
        return {
            "answer": "Aucun produit pertinent retrouvé.",
            "sources": []
        }

    # 2. Augmentation
    context = build_context(products)

    # 3. Generation
    answer = generate_answer(query, context)

    return {
        "answer": answer,
        "sources": [
            {
                "reference": f"Source {index}",
                "name": product["name"],
                "source_file": product["source_file"],
                "similarity": product["similarity"]
            }
            for index, product in enumerate(products, start=1)
        ]
    }


if __name__ == "__main__":

    query = input("Enter your question: ")

    result = answer_question(query)

    print("\n--- ANSWER ---")
    print(result["answer"])

    print("\n--- RETRIEVED SOURCES ---")

    for source in result["sources"]:
        print(
            f"[{source['reference']}] "
            f"{source['name']} | "
            f"{source['source_file']} | "
            f"Similarity: {source['similarity']:.4f}"
        )
