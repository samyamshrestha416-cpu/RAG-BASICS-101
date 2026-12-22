import asyncio
import chromadb
from app.config import settings
from app.llm import embed_query

async def main():
    client = chromadb.PersistentClient(path=settings.chroma_path)
    collection = client.get_or_create_collection(name=settings.collection_name)

    print("total chunks stored:", collection.count())
    sample = collection.peek(limit = 2)
    print("sample ids:", sample["ids"])

    question = "what did ryan discovered under his bedroom table in short."
    query_vector = await embed_query(question)
    result = collection.query(query_embeddings=[query_vector], n_results=3)
    for doc, meta in zip(result["documents"][0], result["metadatas"][0]):
        print(f"[{meta['source']} #{meta['chunk_index']}] {doc[:80]}.")

if __name__ == "__main__":
    asyncio.run(main())