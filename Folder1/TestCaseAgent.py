import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination, TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat, SelectorGroupChat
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
        name="Tester",
        model_client=model_client,
        system_message= "You are a QA tester. When you receive feedback on your test cases, "
        "you must update your test cases to reflect the suggestions. "
        "After incorporating feedback, print the revised list of test cases clearly."

    )

    agent2 = AssistantAgent(
        name="Reviewer",
        model_client=model_client,
        system_message="You are a expert test case reviewer who reviews test cases prepared by agent1"
    )

    text_termination = TextMentionTermination("TERMINATE")
    max_messages_termination = MaxMessageTermination(max_messages=4)

    termination = text_termination | max_messages_termination

    team = SelectorGroupChat(participants=[agent1, agent2],
                             model_client=model_client, termination_condition=termination,
                             allow_repeated_speaker=True)

    await Console(team.run_stream(task="Create 2 test cases for web login page "))
    await model_client.close()

asyncio.run(AgentChat())