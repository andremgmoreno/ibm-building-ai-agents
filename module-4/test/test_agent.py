from unittest.mock import Mock

import pytest
from langchain_core.messages import AIMessage

from agent import TOOL_MAP, YouTubeAgent


def test_agent_returns_direct_answer_without_tool_calls() -> None:
    llm = Mock()
    llm.bind_tools.return_value.invoke.return_value = AIMessage(
        content="Posso ajudar com vídeos do YouTube."
    )

    assert YouTubeAgent(llm).run("Olá") == "Posso ajudar com vídeos do YouTube."


def test_agent_processes_tool_calls_until_final_answer(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    llm = Mock()
    bound_llm = Mock()
    thumbnails_tool = Mock()
    thumbnails_tool.invoke.return_value = [{"url": "https://example.com/thumb.jpg"}]
    monkeypatch.setitem(TOOL_MAP, "get_thumbnails", thumbnails_tool)
    llm.bind_tools.return_value = bound_llm
    bound_llm.invoke.side_effect = [
        AIMessage(
            content="",
            tool_calls=[
                {
                    "name": "extract_video_id",
                    "args": {"url": "https://youtu.be/hfIUstzHs9A"},
                    "id": "extract-id",
                    "type": "tool_call",
                }
            ],
        ),
        AIMessage(
            content="",
            tool_calls=[
                {
                    "name": "get_thumbnails",
                    "args": {"url": "https://youtu.be/hfIUstzHs9A"},
                    "id": "thumbnail-id",
                    "type": "tool_call",
                }
            ],
        ),
        AIMessage(content="Encontrei as miniaturas do vídeo."),
    ]

    assert YouTubeAgent(llm).run("Mostre as miniaturas deste vídeo") == (
        "Encontrei as miniaturas do vídeo."
    )
    assert bound_llm.invoke.call_count == 3


def test_agent_rejects_empty_query() -> None:
    with pytest.raises(ValueError, match="query must not be empty"):
        YouTubeAgent(Mock()).run(" ")


def test_agent_rejects_invalid_tool_round_limit() -> None:
    with pytest.raises(ValueError, match="at least 1"):
        YouTubeAgent(Mock(), max_tool_rounds=0)
