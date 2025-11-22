import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

os.environ[
    "OPENAI_API_KEY"] = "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"

async def AgentChat():
    print("I am inside a function ")

    model_client = OpenAIChatCompletionClient(
        model="gpt-3.5-turbo",
    )

    agent1 = AssistantAgent(
        name="MathTeacher",
        model_client=model_client,
        system_message="You are a math teacher,Explain concepts clearly and ask follow-up "
                       "questions"
    )

    agent2 = AssistantAgent(
        name="Student",
        model_client=model_client,
        system_message="You are a curious student. Ask questions and show your thinking process"
    )

    team = RoundRobinGroupChat(participants=[agent1, agent2],
                               termination_condition=MaxMessageTermination(max_messages=4))

    await Console(team.run_stream(task="Let's discuss what is multiplication and how it works"))
    await model_client.close()

asyncio.run(AgentChat())