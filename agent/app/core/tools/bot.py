import os

from core.helpers.agent import get_llm
from core.helpers.agent import (
    build_rag_retriever,
    build_sql_agent_with_retriever
)
from core.prompts.bot import (
    get_sql_prompt,
    get_retriver_prompt
)
from core.config import DBConfigs, create_db_config
from core.conts import db as vdb, model
from utils.taketime import timeit
from utils.common import get_current_date
from typing import Any, Callable


@timeit
def retrieve_music_data(question: str) -> dict[str, Any]:
    """
    Retrieves detailed information about music, including:
     - Artists: Data about musicians and bands.
     - Albums: Details about album releases.
     - Tracks: Information on individual songs, such as duration and genre.
     - Customers: Data on users who purchase music.
     - Invoices: Records of purchases made by customers, including track details.

    This function allows for complex queries to extract relevant data about music and transactions.
    """
    config = create_db_config(DBConfigs.MUSIC)
    llm = get_llm(model_type=model.ModelType.GROK_CODE)
    return build_sql_agent_with_retriever(
        db_url=config.db_url,
        included_tables=config.allowed_tables,
        prompt_builder=get_sql_prompt,
        llm=llm,
    )(question)


@timeit
def get_artist_description(question: str) -> str:
    """
    Retrieve an artist's description.
    """
    llm = get_llm(model_type=model.ModelType.GROK_FAST)
    return build_rag_retriever(
        vector_path=os.path.join(vdb.VECTOR_DB_PATH, vdb.DESCRIPTIONS),
        prompt_builder=get_retriver_prompt,
        llm=llm
    )(question)



def get_bot_tools() -> list[Callable]:
    return [
        retrieve_music_data,
        get_artist_description,
        get_current_date,
    ]
