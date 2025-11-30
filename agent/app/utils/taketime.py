import time

from functools import wraps
from core.messages import amsg
from utils.logger import Logger
from typing import Any


def timeit(func):

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start_time = time.time()
        Logger.info(amsg.AGENT_TOOL_RUNNING.format(func.__name__))
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        formatted_execution_time = f"{execution_time:.2f}"
        Logger.info(amsg.AGENT_TOOL_EXECUTION_TIME.format(func.__name__, formatted_execution_time))
        return result

    return wrapper
