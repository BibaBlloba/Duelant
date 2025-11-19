from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    API_ID: str
    API_HASH: str
    PHONE_NUMBER: str
    CHAT_USERNAME: str

    @property
    def API_ID(self):
        return self.API_ID

    @property
    def API_HASH(self):
        return self.API_HASH

    @property
    def PHONE_NUMBER(self):
        return self.PHONE_NUMBER

    @property
    def CHAT_USERNAME(self):
        return self.CHAT_USERNAME

    model_config = SettingsConfigDict(env_file='.env', extra='ignore')


settings = Settings()
