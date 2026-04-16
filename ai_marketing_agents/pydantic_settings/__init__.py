import os

from pydantic import BaseModel


class SettingsConfigDict(dict):
    pass


class BaseSettings(BaseModel):
    def __init__(self, **kwargs):
        annotations = getattr(self.__class__, "__annotations__", {})
        for key in annotations:
            env_key = key.upper()
            if env_key in os.environ and key not in kwargs:
                kwargs[key] = os.environ[env_key]
        super().__init__(**kwargs)
