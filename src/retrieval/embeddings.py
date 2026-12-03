import ollama

MODEL_NAME = "embeddinggemma" # https://ollama.com/library/embeddinggemma?utm_source=chatgpt.com
EMBEDDING_DIMENSION = 768

def embed_text(text: str) -> list[float]:
    response = ollama.embed(
        model=MODEL_NAME,
        input=text,
        truncate=False
    )
    
    embeddings = response.embeddings[0]
    
    return embeddings

def embed_document(title: str, text: str) -> list[float]:
    return embed_text(f"title: {title} | text: {text}")


def embed_query(query: str) -> list[float]:
    return embed_text(f"task: search result | query: {query}")

if __name__ == "__main__":
    embedding = embed_document(
        title="Palette 1210",
        text="Palette en plastique PEHD résistante."
    )

    print("Dimensions:", len(embedding))
    print("First 10 values:", embedding[:10])
