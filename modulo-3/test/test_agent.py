from unittest.mock import Mock

from langchain_core.messages import AIMessage

from agent import ToolCallingAgent


def test_agent_returns_direct_content_without_tool_calls() -> None:
    llm = Mock()
    llm.bind_tools.return_value.invoke.return_value = AIMessage(
        content="Uma resposta direta."
    )
    agent = ToolCallingAgent(llm)

    assert agent.run("Olá!") == "Uma resposta direta."


def test_agent_invokes_calculate_tip_and_returns_final_content() -> None:
    llm = Mock()
    bound_llm = Mock()
    llm.bind_tools.return_value = bound_llm

    initial_response = AIMessage(
        content="",
        tool_calls=[
            {
                "name": "calculate_tip",
                "args": {"total_bill": 60.0, "tip_percent": 20.0},
                "id": "tip-call",
                "type": "tool_call",
            }
        ],
    )
    bound_llm.invoke.side_effect = [
        initial_response,
        AIMessage(content="O valor da gorjeta é R$ 12,00."),
    ]
    agent = ToolCallingAgent(llm)

    assert agent.run("Quanto devo dar de gorjeta em R$ 60 a 20%?") == (
        "O valor da gorjeta é R$ 12,00."
    )
