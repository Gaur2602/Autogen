import asyncio
import os

from autogen_agentchat.conditions import MaxMessageTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

from Framework.agentfactory import AgentFactory

os.environ[
    "OPENAI_API_KEY"] = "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"


async def main():
    model_client = OpenAIChatCompletionClient(model="gpt-3.5-turbo")

    factory = AgentFactory(model_client)

    TeacherAgent = factory.Create_Agent1("You are a math tutor. Explain concepts clearly and have a discussion with the student.")
    StudentAgent= factory.Create_Agent2("You are a curious student. Ask questions about the topic to understand it better.")

    team = RoundRobinGroupChat(participants=[TeacherAgent, StudentAgent],
                               termination_condition=MaxMessageTermination(max_messages=4))

    result = await Console(team.run_stream(task="Let's discuss what is multiplication and how it works"))

    # Phase 2: Collect conversation
    discussion_text = ""
    for message in result.messages:
        discussion_text += f"{message.source}: {message.content}\n\n"

    print("\nSaving discussion to file...")

    # Phase 3: Save to file
    await TeacherAgent.run(
        task=f"Create a file named 'multi.txt' and write the following discussion to it:\n\n{discussion_text}"
    )

    print("Discussion saved to multi.txt")
    await model_client.close()

    await model_client.close()


asyncio.run( main() )