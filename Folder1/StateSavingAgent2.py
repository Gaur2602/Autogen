import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_core import CancellationToken
from autogen_ext.models.openai import OpenAIChatCompletionClient

os.environ[
    "OPENAI_API_KEY"] = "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"


async def AgentChat():

    model_client = OpenAIChatCompletionClient(
        model="gpt-3.5-turbo",
    )

    agent1 = AssistantAgent(
        name="assistant1",
        model_client=model_client,
        system_message="You are a  assistant"
    )

    await Console(agent1.run_stream(task="Write a 3 line poem on mount everest"))

   
    agent_state = await agent1.save_state()
    # print(agent_state)



    agent2 = AssistantAgent(
        name="assistant_agent",
        system_message="You are a helpful assistant",
        model_client=model_client,
    )
    await agent2.load_state(agent_state)


    await Console(agent2.run_stream(task="What was the last line of the poem you wrote"))
    await model_client.close()



asyncio.run(AgentChat())