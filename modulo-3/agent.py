from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from tools import ALL_TOOLS, TOOL_MAP


class ToolCallingAgent:
    def __init__(self, llm):
        self.llm_with_tools = llm.bind_tools(ALL_TOOLS)
        self.tool_map = TOOL_MAP

    def run(self, query: str) -> str:
        chat_history = [HumanMessage(content=query)]
        response = self.llm_with_tools.invoke(chat_history)

        if not getattr(response, "tool_calls", None):
            return str(response.content)

        chat_history.append(response)
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_call_id = tool_call["id"]

            selected_tool = self.tool_map.get(tool_name)
            if selected_tool is None:
                tool_result = f"Unknown tool: {tool_name}"
            else:
                tool_result = selected_tool.invoke(tool_args)

            chat_history.append(
                ToolMessage(content=str(tool_result), tool_call_id=tool_call_id)
            )

        final_response: AIMessage = self.llm_with_tools.invoke(chat_history)
        return str(final_response.content)

