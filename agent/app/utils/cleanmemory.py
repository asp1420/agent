import gc

from functools import wraps
from utils.logger import Logger
from core.messages import amsg, emsg
from typing import Any


def free_memory() -> None:
    try:
        gc.collect()
    except Exception:
        pass


def clean_memory(func):
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        free_memory()

        try:
            result = func(*args, **kwargs)
        except Exception as e:
            Logger.error(emsg.GENERIC_ERROR.format(str(e)))
            raise
        finally:
            Logger.info(amsg.CLEAN_UP_MEMORY.format(func.__name__))
            free_memory()

        return result

    return wrapper
