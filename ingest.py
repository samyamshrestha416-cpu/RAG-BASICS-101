import asyncio
from pathlib import Path
import chromadb
from app.config import settings
from app.chunking import chunk_text
from app.llm import embed_documents

async def ingest_folder(folder: str ="data") -> None:
    # open and create a place where all embed fikes can stay
    client = chromadb.PersistentClient(path = settings.chroma_path)
    collection = client.get_or_create_collection (name=settings.collection_name)
# go through each txt file serially
    for file_path in sorted(Path(folder).glob("*txt")):
        text = file_path.read_text(encoding="utf-8")

        chunks = chunk_text(text,  settings.chunk_size, settings.chunk_overlap)
        if not chunks:
            continue
        vectors = await embed_documents(chunks)
        ids = [f"{file_path.name}::{i}" for i in range(len(chunks))]
        metadatas = [{"source": file_path.name, "chunk_index": i} for i in range(len(chunks))]
        collection.upsert(
            ids = ids,
            embeddings = vectors,
            documents = chunks,
            metadatas = metadatas,
        )
        print(f"{file_path.name}: stored {len(chunks)} chunks")


if __name__ == "__main__":
    asyncio.run(ingest_folder())

