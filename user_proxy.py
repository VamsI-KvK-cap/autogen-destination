from autogen_agentchat.agents import UserProxyAgent, AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

user_proxy = UserProxyAgent("user_proxy")

model_client = OpenAIChatCompletionClient(model="gpt-4o", api_key="sk-xxx")

assistant = AssistantAgent(
    name="assistant",
    system_message="You are a helpful assistant.",
    model_client=model_client,
    max_consecutive_auto_reply=10,
)