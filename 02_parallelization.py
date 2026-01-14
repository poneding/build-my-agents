import os

from openai import OpenAI
from openai.types.chat import (
    ChatCompletionSystemMessageParam,
    ChatCompletionUserMessageParam,
)

client = OpenAI(
    base_url=os.getenv("AI_BASE_URL"),
    api_key=os.getenv("AI_API_KEY"),
)


def call_llm(user_prompt: str, system_prompt: str = "") -> str:
    messages = [
        ChatCompletionUserMessageParam(role="user", content=user_prompt),
        ChatCompletionSystemMessageParam(role="system", content=system_prompt),
    ]

    resp = client.chat.completions.create(
        model=os.getenv("AI_MODEL") or "gpt-5", messages=messages
    )

    return resp.choices[0].message.content or ""
