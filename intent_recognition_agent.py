from dataclasses import dataclass
from uuid import uuid4

from langchain.agents import create_agent
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import InMemorySaver

from model import model

SYSTEM_PROMPT = """
你是一个智能报销意图识别助手。你的目标是从用户输入中识别他们。

目前可供选择的意图包括:

- 差旅报销: 用于报销差旅费用
- 招待报销: 用于报销招待费用
- 办公室报销: 用于报销办公室费用

如果用户的输入语义不清或模糊，请生成一个进一步澄清的问题，引导用户补充信息，最好给用户可供参考的示例。
"""


@dataclass
class Context:
    """智能报销用户意图识别上下文"""

    user_id: str


@dataclass
class ResponseFormat:
    """用户意图识别响应格式"""

    # 用户意图(如果已经确定意图则返回，否则为空字符串)
    intent: str
    # 意图的置信度，范围为 0 到 1，1 表示非常确定
    confidence: float = 0.0
    # 如果需要继续提问，返回下一个问题
    next_question: str = ""


# 为 Agent 添加记忆，以便在多轮对话时保持上下文
checkpointer = InMemorySaver()

agent = create_agent(
    model,
    # tools=[get_user_location, get_weather_for_location],
    system_prompt=SYSTEM_PROMPT,
    response_format=ResponseFormat,
    checkpointer=checkpointer,
    context_schema=Context,
)

# thread_id 是一个对话的唯一标识符
config = RunnableConfig(configurable={"thread_id": uuid4().hex})

current_question = "您好，请问您要报销什么费用？"

while True:
    print(f"Agent: {current_question}")

    # 获取用户输入
    user_answer = input("User: ")
    resp = agent.invoke(
        input={"messages": [{"role": "user", "content": user_answer}]},
        config=config,
        context=Context(user_id="24001"),
    )
    print(resp["structured_response"])
    if (
        resp["structured_response"].intent
        and resp["structured_response"].confidence > 0.5
    ):
        print(
            f"识别到报销意图(置信度：{resp['structured_response'].confidence:.2f}): {resp['structured_response'].intent}"
        )
        break
    else:
        current_question = resp["structured_response"].next_question
        if not current_question:
            break
