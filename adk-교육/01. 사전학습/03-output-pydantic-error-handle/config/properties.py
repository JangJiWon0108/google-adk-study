from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # 환경변수
    GEMINI_API_KEY : str
    GEMINI_MODEL_TYPE : str
    OPENAI_API_KEY : str
    OPENAI_MODEL_TYPE : str

    # env 경로
    model_config = SettingsConfigDict(
        env_file = ".env"
    )