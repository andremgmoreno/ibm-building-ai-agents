import pytest
from langsmith import testing as t

from agent import add_agent
from user_prompt import USER_PROMPTS


@pytest.mark.parametrize("prompt", USER_PROMPTS)
@pytest.mark.langsmith(test_suite_name="module-1-agent-prompts")
def test_agent_responds_to_user_prompt(prompt: str) -> None:
    t.log_inputs({"prompt": prompt})
    response = add_agent.invoke({"messages": [("human", prompt)]})
    answer = response["messages"][-1].text
    t.log_outputs({"answer": answer})

    assert isinstance(answer, str)
    assert answer.strip()
