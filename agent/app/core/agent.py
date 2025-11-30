import os

from langchain_core.messages.ai import AIMessageChunk
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from core.conts.db import HISTORY_DB_PATH
from core.conts import AgentType
from core.conts.agent import STRANGE_REASONING_CHARS
from core.agents.factory import AgentFactory
from typing import AsyncGenerator, Any


async def run_agent(
    question: str,
    agent_type: AgentType
) -> AsyncGenerator[str, Any]:

    async with AsyncSqliteSaver.from_conn_string(
        os.path.join(HISTORY_DB_PATH, 'history.db')
    ) as memory:

        graph = AgentFactory.create(agent_type=agent_type, memory=memory)

        streaming_enabled = False
        config = {"configurable": {"thread_id": "1"}}
        input = {'messages': [HumanMessage(content=question)]}

        async for message_batch in graph.astream(
            input=input,
            config=config,
            stream_mode='messages'
        ):
            for message in message_batch:
                if isinstance(message, AIMessageChunk) and \
                    streaming_enabled and message.content:
                    if len(message.content) == 1 and \
                        (message.content in STRANGE_REASONING_CHARS):
                        continue
                    yield f'{message.content}'
                elif isinstance(message, dict):
                    node = message.get('langgraph_node')
                    streaming_enabled = (node == 'agent')