import os

from dotenv import load_dotenv
<<<<<<< Updated upstream
=======
from langchain.chat_models import init_chat_model
from openai import OpenAI
>>>>>>> Stashed changes

# from langchain.chat_models import BaseChatModel, init_chat_model
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

load_dotenv()


<<<<<<< Updated upstream
model = ChatOpenAI(
=======
# model = ChatOpenAI(
#     base_url=os.getenv("AI_BASE_URL"),
#     api_key=SecretStr(os.getenv("AI_API_KEY") or ""),
#     model=os.getenv("AI_MODEL") or "Zhipu/GLM4.6",
# )

langchain_model = init_chat_model(
>>>>>>> Stashed changes
    base_url=os.getenv("AI_BASE_URL"),
    api_key=SecretStr(os.getenv("AI_API_KEY") or ""),
    model=os.getenv("AI_MODEL") or "Zhipu/GLM4.6",
)

<<<<<<< Updated upstream
# model = init_chat_model(
#     base_url=os.getenv("AI_BASE_URL"),
#     api_key=os.getenv("AI_API_KEY"),
#     model=os.getenv("AI_MODEL"),
#     model_provider="openai",
# )
=======
openai_model = OpenAI(
    base_url=os.getenv("AI_BASE_URL"),
    api_key=os.getenv("AI_API_KEY"),
)
>>>>>>> Stashed changes
