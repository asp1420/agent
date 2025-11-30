from langgraph.graph.state import CompiledStateGraph
from langgraph.prebuilt import create_react_agent
from langgraph.types import Checkpointer
from core.conts import AgentType
from core.messages import emsg
from core.tools.bot import get_bot_tools
from core.prompts.bot import get_bot_assistant_promt
from core.helpers.hooks import model_hook_trim_messages
from core.helpers.agent import get_llm


AGENT_CONFIG = {
    AgentType.BOT: {
        "tools": get_bot_tools,
        "prompt": get_bot_assistant_promt,
    },
}


class AgentFactory:

    @staticmethod
    def create(
        agent_type: AgentType,
        memory: Checkpointer,
    ) -> CompiledStateGraph:

        if agent_type not in AGENT_CONFIG:
            raise ValueError(emsg.AGENT_CREATING_ERROR.format(agent_type))

        cfg = AGENT_CONFIG[agent_type]

        return create_react_agent(
            model=get_llm(),
            tools=cfg["tools"](),
            prompt=cfg["prompt"](),
            checkpointer=memory,
            pre_model_hook=model_hook_trim_messages,
        )
