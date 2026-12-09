import json

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.language_models import BaseChatModel

from youtube_tools import TOOL_MAP, YOUTUBE_TOOLS


class YouTubeAgent:
    def __init__(self, llm: BaseChatModel, *, max_tool_rounds: int = 8) -> None:
        if max_tool_rounds < 1:
            raise ValueError("max_tool_rounds must be at least 1.")
        self.llm_with_tools = llm.bind_tools(YOUTUBE_TOOLS)
        self.max_tool_rounds = max_tool_rounds

    def run(self, query: str) -> str:
        if not query.strip():
            raise ValueError("query must not be empty.")

        messages = [HumanMessage(content=query)]
        response = self.llm_with_tools.invoke(messages)

        for _ in range(self.max_tool_rounds):
            tool_calls = getattr(response, "tool_calls", None)
            if not tool_calls:
                return str(response.content)

            messages.append(response)
            for tool_call in tool_calls:
                tool_name = tool_call["name"]
                selected_tool = TOOL_MAP.get(tool_name)
                if selected_tool is None:
                    raise ValueError(f"Model requested unknown tool '{tool_name}'.")

                result = selected_tool.invoke(tool_call["args"])
                content = (
                    json.dumps(result, ensure_ascii=False)
                    if isinstance(result, (dict, list))
                    else str(result)
                )
                messages.append(
                    ToolMessage(content=content, tool_call_id=tool_call["id"])
                )

            response: AIMessage = self.llm_with_tools.invoke(messages)

        if getattr(response, "tool_calls", None):
            raise RuntimeError(
                f"Agent exceeded the limit of {self.max_tool_rounds} tool rounds."
            )
        return str(response.content)
