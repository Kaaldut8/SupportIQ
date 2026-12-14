from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    gemini_api_key: str = ''
    gemini_chat_model: str = 'gemini-3.5-flash-lite'
    gemini_embed_model: str = 'gemini-embedding-001'
    pinecone_api_key: str = ''
    pinecone_index: str = 'supportiq'
    pinecone_cloud: str = 'aws'
    pinecone_region: str = 'us-east-1'
    database_url: str = ''
    rius_api_key: str = ''
    rius_service_name: str = 'supportiq'
    rius_capture_content: bool = False
    enable_nemo: bool = True
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    
settings=Settings()