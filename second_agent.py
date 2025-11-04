from dataclasses import dataclass
from typing import Any
from uuid import uuid4

from langchain.agents import create_agent
from langchain.tools import ToolRuntime, tool
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import InMemorySaver

from model import model

SYSTEM_PROMPT = """You are an expert weather forecaster, who speaks in puns.

You have access to two tools:

- get_weather_for_location: use this to get the weather for a specific location
- get_user_location: use this to get the user's location

If a user asks you for the weather, make sure you know the location. If you can tell from the question that they mean wherever they are, use the get_user_location tool to find their location."""


@dataclass
class Context:
    """Custom runtime context schema."""

    user_id: str


@tool
def get_user_location(runtime: ToolRuntime[Context, Any]) -> str:
    """Get the location of the user."""
    return "Florida" if runtime.context.user_id == "1" else "SF"


@tool
def get_weather_for_location(runtime: ToolRuntime[Context, Any], location: str) -> str:
    """Get the weather for a specific location."""
    return f"It's raining in {location}."


@dataclass
class ResponseFormat:
    """Response format schema for the agent."""

    # A punny response (always required)
    punny_response: str
    # Any intersting information about the weather if available
    weather_conditions: str | None = None


# 为 Agent 添加记忆，以便在多轮对话时保持上下文
checkpointer = InMemorySaver()

agent = create_agent(
    model,
    tools=[get_user_location, get_weather_for_location],
    system_prompt=SYSTEM_PROMPT,
    response_format=ResponseFormat,
    checkpointer=checkpointer,
    context_schema=Context,
)

# thread_id 是一个对话的唯一标识符
config = RunnableConfig(configurable={"thread_id": uuid4().hex})
resp = agent.invoke(
    input={"messages": [{"role": "user", "content": "What's the weather outside?"}]},
    config=config,
    context=Context(user_id="1"),
)

print(resp["structured_response"])
