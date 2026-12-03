
from src.retrieval.embeddings import embed_document
from src.database.repository import get_all_products, save_embeddings


def index_products():
    products= get_all_products()
    
    for product in products:
        product_id = product["id"]
        rag_text = product["rag_text"]
        
        embedding = embed_document(product["name"], rag_text)
        
        save_embeddings(product_id, embedding)
        
        print(f"Indexed: {product['name']}")

if __name__ == "__main__":
    index_products()