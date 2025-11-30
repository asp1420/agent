import os

from abc import ABC, abstractmethod
from enum import Enum, auto
from ast import literal_eval
from core.messages import emsg
from typing import Any, Protocol


class DatabaseConfigProtocol(Protocol):
    @property
    def db_url(self) -> str: ...
    @property
    def allowed_tables(self) -> list[str] | None: ...
    @property
    def db_user(self) -> str | None: ...
    @property
    def db_password(self) -> str | None: ...
    @property
    def db_host(self) -> str | None: ...
    @property
    def db_port(self) -> str | None: ...
    @property
    def db_name(self) -> str | None: ...


class SystemConfigs(Enum):
    APP = auto()


# The value of this enum must match with the name of the database
class DBConfigs(str, Enum):
    MUSIC = 'chinook'


class BaseConfiguration(ABC):

    def __init__(self) -> None:
        self.config: dict[str, Any] = dict()
        self._load_config()

    @abstractmethod
    def _load_config(self) -> None: ...

    def get_property(self, property_name: str, default: Any = None) -> Any:
        return self.config.get(property_name, default)


class AppConfiguration(BaseConfiguration):

    def _load_config(self) -> None:
        super()._load_config()
        self.config.update({
            'XAI_API_KEY': os.getenv('XAI_API_KEY'),
        })

    @property
    def api_key(self) -> str | None:
        return self.get_property('XAI_API_KEY')


class PostgresQLDBConfiguration(BaseConfiguration, ABC):

    def _load_config(self) -> None:
        super()._load_config()
        self.config.update({
            'DB_USER': os.getenv('DB_USER'),
            'DB_PASSWORD': os.getenv('DB_PASSWORD'),
            'DB_HOST': os.getenv('DB_HOST'),
            'DB_PORT': os.getenv('DB_PORT')
        })

    @property
    def db_user(self) -> str | None:
        return self.get_property('DB_USER')

    @property
    def db_password(self) -> str | None:
        return self.get_property('DB_PASSWORD')

    @property
    def db_host(self) -> str | None:
        return self.get_property('DB_HOST')

    @property
    def db_port(self) -> str | None:
        return self.get_property('DB_PORT')

    @property
    @abstractmethod
    def db_name(self) -> str | None: ...

    @property
    @abstractmethod
    def allowed_tables(self) -> list[str] | None: ...

    @property
    def db_url(self) -> str:
        return f'postgresql+psycopg2://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}'


class SQLiteDBConfiguration(BaseConfiguration, ABC):

    def _load_config(self) -> None:
        super()._load_config()
        self.config.update({
            'DB_NAME': os.getenv('DB_NAME'),
        })

    @property
    def db_name(self) -> str:
        return self.get_property('DB_NAME')

    @property
    @abstractmethod
    def allowed_tables(self) -> list[str] | None: ...

    @property
    def db_url(self) -> str:
        return f'sqlite:////api/{self.db_name}'


class MusicDBConfiguration(SQLiteDBConfiguration):

    def _load_config(self) -> None:
        super()._load_config()
        self.config.update({
            'MUSIC_DB_NAME': os.getenv('MUSIC_DB_NAME'),
            'MUSIC_ALLOWED_TABLES': os.getenv('MUSIC_ALLOWED_TABLES'),
        })

    @property
    def db_name(self) -> str | None:
        return self.get_property('MUSIC_DB_NAME')

    @property
    def allowed_tables(self) -> list[str] | None:
        tables = self.get_property('MUSIC_ALLOWED_TABLES', default=None)
        return literal_eval(tables) if tables else tables


def create_db_config(conf_type: DBConfigs) -> DatabaseConfigProtocol:
    match conf_type:
        case DBConfigs.MUSIC:
            return MusicDBConfiguration()


def create_system_config(conf_type: SystemConfigs) -> BaseConfiguration:
    match conf_type:
        case SystemConfigs.APP:
            return AppConfiguration()
        case _:
            raise ValueError(emsg.CONFIG_NOT_IMPLEMENTED_ERROR.format(conf_type))
