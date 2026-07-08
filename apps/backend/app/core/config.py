from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Ratino AI Platform"

    AI_PROVIDER: str = "mock"

    OPENAI_API_KEY: str = ""

    OPENAI_MODEL: str = "gpt-5"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
