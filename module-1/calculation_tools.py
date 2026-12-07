from typing import Dict, List, Union
from langchain.tools import tool
import re


def _extract_numbers(inputs: str) -> List[float]:
    matches = re.findall(
        r"[-+]?(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d*\.\d+|\d+)",
        inputs,
    )
    return [float(match.replace(",", "")) for match in matches]


@tool
def add_numbers(inputs: str) -> Dict[str, Union[float, str]]:
    """Extracts and adds all numbers from the input."""
    numbers = _extract_numbers(inputs)
    if not numbers:
        return {"result": "No numbers found in the input."}
    return {"result": sum(numbers)}


@tool
def multiply_numbers(inputs: str) -> Dict[str, Union[float, str]]:
    """Extracts and multiplies all numbers from the input."""
    numbers = _extract_numbers(inputs)
    if not numbers:
        return {"result": "No numbers found in the input."}
    product = 1.0
    for number in numbers:
        product *= number
    return {"result": product}


@tool
def subtract_numbers(inputs: str) -> Dict[str, Union[float, str]]:
    """Extracts numbers and subtracts each subsequent number from the first."""
    numbers = _extract_numbers(inputs)
    if not numbers:
        return {"result": "No numbers found in the input."}
    difference = numbers[0]
    for number in numbers[1:]:
        difference -= number
    return {"result": difference}


@tool
def divide_numbers(inputs: str) -> Dict[str, Union[float, str]]:
    """Extracts numbers and divides the first by each subsequent number."""
    numbers = _extract_numbers(inputs)
    if not numbers:
        return {"result": "No numbers found in the input."}
    quotient = numbers[0]
    for number in numbers[1:]:
        if number == 0:
            return {"result": "Cannot divide by zero."}
        quotient /= number
    return {"result": quotient}
