from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str
    app_name: str
    mongo_url: str
    mongo_db_name: str
    mongo_test_db_name: str

settings = Settings()
