import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

os.environ[
    "OPENAI_API_KEY"] = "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"

async def AgentChat():
    print("I am inside a function ")

    model_client = OpenAIChatCompletionClient(
        model="gpt-3.5-turbo",
    )

    assistant = AssistantAgent(
        name="assistant1",
        model_client=model_client,
    )

    # result = await assistant.run(task="What is 25 * 8?")
    # print(result.messages)
    await Console(assistant.run_stream(task="What is 25 * 8?"))

    await model_client.close()


asyncio.run(AgentChat())

