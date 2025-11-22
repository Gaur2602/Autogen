from autogen_agentchat.agents import AssistantAgent

from Framework.mcp_config import mcp_config


class AgentFactory:

    def __init__(self,model_client):
        self.model_client = model_client
        self.mcp_config = mcp_config()


    def Create_Agent1(self,system_message):
        Agent1 = AssistantAgent(name="MathTutor", model_client=self.model_client, workbench=self.mcp_config.create_file_mcp(),
                                    system_message=system_message)

        return Agent1



    def Create_Agent2(self,system_message):
        Agent2 = AssistantAgent(name="Student", model_client=self.model_client,workbench=self.mcp_config.create_file_mcp(),system_message=system_message)

        return Agent2

