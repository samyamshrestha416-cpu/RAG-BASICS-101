from google import genai 
from google.genai import types
from app.config import settings

client = genai.Client(api_key = settings.gemini_api_key)

async def embed_documents(texts: list[str]) -> list[list[float]]:
    result = await client.aio.models.embed_content(
        model = settings.embedding_model,
        contents = texts,
        config = types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT",
            output_dimensionality=settings.embedding_dims,

        ),
        
    )
    return [e.values for e in result.embeddings]

async def embed_query(text:str) -> list[float]:
    result = await client.aio.models.embed_content(
            model = settings.embedding_model,
            contents = text,
            config = types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY",
                output_dimensionality=settings.embedding_dims,
    
            ),
    )
    return result.embeddings[0].values