
from src.database.repository import search_similar_products

from .embeddings import embed_query


def retrieve(query: str, top_k: int = 5) -> list[dict]:

    query_embedding = embed_query(query)

    products = search_similar_products(
        query_embedding,
        top_k
    )

    return products


if __name__ == "__main__":

    query = input("Enter your query: ")

    results = retrieve(query)

    for product in results:
        print(f"\nProduct: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Similarity: {product['similarity']:.4f}")
        print(f"Source: {product['source_file']}")
