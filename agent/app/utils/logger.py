import logging

from rich.logging import RichHandler
from typing import Any

logger = logging.getLogger('agent')
logger.setLevel(logging.INFO)

log_format = '%(message)s'
logging.basicConfig(
    format=log_format,
    handlers=[
        RichHandler()
    ]
)


class Logger:

    @staticmethod
    def info(message: Any) -> None:
        logger.info(f'[white]{message}[/]', extra={"markup": True})

    @staticmethod
    def warning(message: Any) -> None:
        logger.warning(f'[bold yellow]{message}[/]', extra={"markup": True})

    @staticmethod
    def error(message: Any) -> None:
        logger.error(f'[bold red]{message}[/]', extra={"markup": True})

    @staticmethod
    def critical(message: Any) -> None:
        logger.critical(f'[bold red]{message}[/]', extra={"markup": True})