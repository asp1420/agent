from rich.console import Console
from rich.panel import Panel
from langchain_xai import ChatXAI
from langchain_core.documents.base import Document
from langchain_core.output_parsers.string import StrOutputParser
from langchain_core.runnables.passthrough import RunnablePassthrough
from langchain_core.runnables import RunnableMap
from langchain_community.agent_toolkits import create_sql_agent
from langchain_community.utilities import SQLDatabase
from langchain_community.vectorstores import FAISS
from sqlalchemy import create_engine, inspect
from core.helpers.embedding import get_embedding
from core.conts import model
from core.messages import amsg
from core.config import create_system_config, SystemConfigs
from utils.cleanmemory import clean_memory
from utils.common import get_current_date
from utils.logger import Logger
from typing import Callable, Any


def get_llm(
    model_type: model.ModelType=model.ModelType.GROK_FAST
) -> ChatXAI:
    try:
        app_config = create_system_config(SystemConfigs.APP)
        llm = ChatXAI(
            model=model_type.value,
            api_key=app_config.api_key,
            streaming=True,
            temperature=0.3
        )
        Logger.info(amsg.LOADING_LLM_CHAT)
    except Exception as e:
        Logger.critical(str(e))
        raise ValueError(e)
    return llm


def format_docs(docs: list[Document]) -> str:
    context = "\n\n".join(doc.page_content for doc in docs)
    console = Console()
    console.print(
        Panel.fit(
            context,
            title='📖  RAG Context',
            border_style="bold white",
            title_align='left'
        )
    )
    return context


def build_sql_agent_with_retriever(
    db_url: str,
    included_tables: list[str] | None,
    prompt_builder: Callable[[SQLDatabase], str],
    llm: ChatXAI,
    use_date: bool = True
) -> Callable[[str], dict[str, Any]]:

    @clean_memory
    def agent_function(question: str) -> dict[str, Any]:
        try:

            engine = create_engine(db_url)
            inspector = inspect(engine)
            all_tables = set(inspector.get_table_names() + inspector.get_view_names())
            ignored_tables = [table for table in all_tables if table not in included_tables]

            db = SQLDatabase.from_uri(
                database_uri=db_url,
                ignore_tables=ignored_tables,
                view_support=True
            )
            if use_date:
                prompt = prompt_builder(db, get_current_date())
            else:
                prompt = prompt_builder(db)

            agent = create_sql_agent(
                llm=llm,
                db=db,
                prompt=prompt,
                verbose=True,
                agent_type="tool-calling"
            )
            agent.return_intermediate_steps = True
            return agent.invoke({"input": question})
        except Exception as e:
            Logger.error(str(e))
            raise ValueError(e)

    return agent_function


def build_rag_retriever(
    vector_path: str,
    prompt_builder: Callable,
    llm: ChatXAI
) -> Callable[[str], dict[str, Any]]:

    @clean_memory
    def chain_retriever(question: str) -> dict[str, Any]:
        try:
            embedding = get_embedding()
            vector_store = FAISS.load_local(
                folder_path=vector_path,
                embeddings=embedding,
                allow_dangerous_deserialization=True
            )
            retriever = vector_store.as_retriever(search_kwargs={"k": 5})
            chain = (
                RunnableMap({
                'context': retriever | format_docs,
                'input': RunnablePassthrough()
            }) | prompt_builder() | llm | StrOutputParser())
            result = chain.invoke(question)
        except Exception as e:
            Logger.error(str(e))
            raise ValueError(e)
        return result

    return chain_retriever
