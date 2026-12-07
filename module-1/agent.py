from langchain.agents import create_agent
from calculation_tools import add_numbers, multiply_numbers, subtract_numbers, divide_numbers
from llm import create_llm
from wikipedia_tool import search_wikipedia

add_agent = create_agent(
    model=create_llm(),
    tools=[
        add_numbers,
        multiply_numbers,
        subtract_numbers,
        divide_numbers,
        search_wikipedia,
    ],
    system_prompt="You are a helpful mathematical assistant.",
)

