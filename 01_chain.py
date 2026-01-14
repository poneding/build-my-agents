import os
from typing import List

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("AI_BASE_URL"),
    api_key=os.getenv("AI_API_KEY"),
)


def call_llm(user_prompt: str, system_prompt: str = "") -> str:
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    resp = client.chat.completions.create(
        model=os.getenv("AI_MODEL") or "gpt-5", messages=messages
    )

    return resp.choices[0].message.content or ""


def chain(input: str, prompts: List[str]) -> str:
    result = input
    for i, prompt in enumerate(prompts, 1):
        print(f"\nStep {i}:")
        result = call_llm(f"{prompt}\n{result}")
        print(result)
    return result


writing_processing_steps = [
    """
    请根据以下主题写一篇文章大纲。

    主题：
    """,
    """
    请根据大纲，写一篇文章。
    
    大纲如下：
    """,
]

result = chain("AI Agent 从零到一", writing_processing_steps)
