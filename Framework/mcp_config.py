from autogen_ext.tools.mcp import StdioServerParams, McpWorkbench


class mcp_config:

    def __init__(self):
        pass

    def create_file_mcp(self):
        filesystem_server_params = StdioServerParams(command="npx",
                                                     args=[
                                                         "-y",
                                                         "@modelcontextprotocol/server-filesystem",
                                                         "C:/Users/hp/PycharmProjects/AutogenAgentic"],
                                                     read_timeout_seconds=60,
                                                     )
        return McpWorkbench(server_params=filesystem_server_params)