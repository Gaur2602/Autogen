import asyncio
import os

from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

os.environ[
    "OPENAI_API_KEY"] = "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"


async def main():
    model_client = OpenAIChatCompletionClient( model="gpt-3.5-turbo" )

    assistant = AssistantAgent( name="MathTutor", model_client=model_client,
                                system_message="You are helpful math tutor.Help the user solve math problems step by step"
                                               "When the user says 'THANKS DONE' or similar, acknowledge and say 'LESSON COMPLETE' to end session." )
    # Use input() to get user input from console, that is human in the loop
    user_proxy = UserProxyAgent( name="Student",input_func=input )

    team = RoundRobinGroupChat( participants=[user_proxy, assistant],
                                termination_condition=TextMentionTermination( "LESSON COMPLETE" ) )

    await Console(team.run_stream(task = "I need help with algebra problem"))


asyncio.run( main() )