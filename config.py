from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    gemini_api_key : str
    embedding_model : str ="gemini-embedding-001"
    embedding_dims : int = 768
    chunk_size : int = 200 #need to  be 1000
    chunk_overlap: int  = 40 #nedd to be 150
    chroma_path:str = "chroma_data"
    collection_name:str = "documents"
    chat_model: str = "gemini-3.5-flash-lite"

settings = Settings()