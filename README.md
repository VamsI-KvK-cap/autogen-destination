from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core import CancellationToken
from autogen_agentchat.messages import TextMessage

model_client = OpenAIChatCompletionClient(model="gpt-4o", api_key="sk-xxx", seed=42, temperature=0)

assistant = AssistantAgent(
    name="assistant",
    system_message="You are a helpful assistant.",
    model_client=model_client,
)

async def main() -> None:
    user_input = input("User: ")
    response = await assistant.on_messages([TextMessage(content=user_input, source="user")], CancellationToken())
    print("Assistant:", response.chat_message.to_text())

asyncio.run(main())