def build_context(products: list[dict]) -> str:

    sections = []

    for index, product in enumerate(products, start=1):

        section = (
            f"[Source {index}]\n"
            f"Fichier : {product['source_file']}\n"
            f"{product['rag_text']}"
        )

        sections.append(section)

    return "\n\n---\n\n".join(sections)