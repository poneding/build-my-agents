from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from model import langchain_model


def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's raining in {city}."


# memory
checkpointer = InMemorySaver()

agent = create_agent(
    langchain_model,
    tools=[get_weather],
    system_prompt="You're a helpful assistant.",
    # temperature=0,
    checkpointer=checkpointer,
)

config = {"configurable": {"thread_id": "1"}}
resp = agent.invoke(
    input={
        "messages": [{"role": "user", "content": "What's the weather like in Paris?"}]
    },
    config=config,
)

resp2 = agent.invoke(
    input={
        "messages": [{"role": "user", "content": "What's the weather like in Beijing?"}]
    },
    config=config,
)

print(resp)
print(resp2)
