from typing import ClassVar, TypeVar

from pydantic import BaseModel
from wireup import container

Model = TypeVar("Model", bound="BaseModel")


class ConfigModel(BaseModel):
    __key__ = ClassVar[str]

    @classmethod
    def build(cls: type[Model]) -> Model:
        key = cls.__key__

        if key == "__main__":
            params = container.params.get_all()
        else:
            params = container.params.get(cls.__key__)
        return cls.model_validate(params)


class AppConfig(ConfigModel):
    __key__ = "application"

    app_name: str
    app_version: str


class DatabaseConfig(ConfigModel):
    __key__ = "database"

    engine: str
    user: str
    password: str
    host: str
    port: int
    name: str
    timezone: str


class Config(ConfigModel):
    __key__ = "__main__"

    database: DatabaseConfig
    email: str
