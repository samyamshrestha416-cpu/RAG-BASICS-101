import chromadb
client  = chromadb.PersistentClient(path = "chroma_data")
#yesle new colllection and it reuse it
collection = client.get_or_create_collection(name = "demo")
collection.add(
    ids = ["a","b","c"],
    embeddings=[[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.9, 0.1, 0.0]],
    documents=["apple", "banana", "red apple"],
    metadatas=[{"source": "demo"}, {"source": "demo"}, {"source": "demo"}],
)

result = collection.query(
    query_embeddings=[[1.0, 0.0, 0.0]],
    n_results=2,
)
print("ids:", result["ids"])
print("documents:", result["documents"])