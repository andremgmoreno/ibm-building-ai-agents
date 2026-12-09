from langchain.agents import create_agent

from data_tools import DATA_TOOLS
from llm import create_llm


data_agent = create_agent(
    model=create_llm(),
    tools=DATA_TOOLS,
    system_prompt=(
        "You are DataWizard, a data science assistant. Use the available tools to inspect "
        "and analyze local CSV datasets. Discover datasets before analyzing them, summarize "
        "their columns and types, and identify the target column. Choose classification for "
        "categorical targets and regression for numeric continuous targets. Only report "
        "metrics returned by the evaluation tools; do not claim a model was evaluated if a "
        "tool returns an error."
    ),
)
