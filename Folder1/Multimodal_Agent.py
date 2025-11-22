import asyncio
import os
from io import BytesIO

import requests
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import MultiModalMessage
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core import Image as AGImage
from PIL import Image

os.environ[
    "OPENAI_API_KEY"] = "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"

async def AgentChat():

    model_client = OpenAIChatCompletionClient(
        model="gpt-4o",
    )

    assistant = AssistantAgent(
        name="assistant1",
        model_client=model_client,
    )

    pil_image = Image.open(BytesIO(requests.get("https://picsum.photos/300/200").content))
    img = AGImage(pil_image)

    multi_modal_message = MultiModalMessage(content=["Can you describe the content of this image?", img], source="User")


    await Console(assistant.run_stream(task=multi_modal_message))
    await model_client.close()



asyncio.run(AgentChat())