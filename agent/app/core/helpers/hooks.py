from langchain_core.messages.utils import (
    trim_messages,
    count_tokens_approximately
)
from typing import Any


def model_hook_trim_messages(state)-> dict[str, Any]:
    trimmed_messages = trim_messages(
        state["messages"],
        strategy="last",
        token_counter=count_tokens_approximately,
        max_tokens=4096,
        start_on="human",
        end_on=("human", "tool"),
    )
    return {"llm_input_messages": trimmed_messages}
