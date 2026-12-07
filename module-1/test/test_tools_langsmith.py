from typing import Union
from unittest.mock import patch

import pytest
from langsmith import testing as t
from requests.exceptions import JSONDecodeError

from calculation_tools import add_numbers, divide_numbers, multiply_numbers, subtract_numbers
from wikipedia_tool import search_wikipedia


CALCULATION_TOOLS = {
    "add": add_numbers,
    "multiply": multiply_numbers,
    "subtract": subtract_numbers,
    "divide": divide_numbers,
}


@pytest.mark.parametrize(
    ("operation", "inputs", "expected"),
    [
        pytest.param("add", "10,000,000 and 5", 10000005.0, id="add-thousands"),
        pytest.param("add", "-1,000.5 and 0.5", -1000.0, id="add-negative-decimal"),
        pytest.param("multiply", "10,000,000 and 0.75", 7500000.0, id="multiply-thousands"),
        pytest.param("subtract", "10,000,000 and 2,000,000", 8000000.0, id="subtract-thousands"),
        pytest.param("divide", "10,000,000 and 4", 2500000.0, id="divide-thousands"),
        pytest.param("divide", "10 and 0", "Cannot divide by zero.", id="divide-by-zero"),
        pytest.param("add", "no numeric values", "No numbers found in the input.", id="no-numbers"),
    ],
)
@pytest.mark.langsmith(test_suite_name="module-1-calculation-tools")
def test_calculation_tool(operation: str, inputs: str, expected: Union[float, str]) -> None:
    t.log_inputs({"operation": operation, "inputs": inputs})
    result = CALCULATION_TOOLS[operation].invoke({"inputs": inputs})
    t.log_reference_outputs({"result": expected})
    t.log_outputs(result)

    assert result == {"result": expected}


@pytest.mark.langsmith(test_suite_name="module-1-wikipedia-tool")
def test_search_wikipedia_returns_api_result() -> None:
    query = "Canada"
    expected = "Wikipedia summary"
    t.log_inputs({"query": query})

    with patch("wikipedia_tool._wikipedia_api") as wikipedia_api:
        wikipedia_api.run.return_value = expected
        result = search_wikipedia.invoke({"query": query})
        wikipedia_api.run.assert_called_once_with(query)

    t.log_reference_outputs({"answer": expected})
    t.log_outputs({"answer": result})
    assert result == expected


@pytest.mark.langsmith(test_suite_name="module-1-wikipedia-tool")
def test_search_wikipedia_reports_invalid_api_response() -> None:
    query = "Canada"
    expected = "Wikipedia returned an invalid response. Please retry the query later."
    t.log_inputs({"query": query})

    with patch("wikipedia_tool._wikipedia_api") as wikipedia_api:
        wikipedia_api.run.side_effect = JSONDecodeError("Expecting value", "", 0)
        result = search_wikipedia.invoke({"query": query})

    t.log_reference_outputs({"answer": expected})
    t.log_outputs({"answer": result})
    assert result == expected
