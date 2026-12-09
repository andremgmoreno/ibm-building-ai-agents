# IBM Building AI Agents

This study project documents my progress through IBM's **Building AI Agents** course. Each module introduces new concepts and demonstrates how to build agents with LangChain.

## Contents

- [Module 1: Math and Wikipedia Agent](#module-1-math-and-wikipedia-agent)
- [Module 2: LLM-Powered Data Science](#module-2-llm-powered-data-science)
- [Module 3: Interactive Tool-Calling Agent](#module-3-interactive-tool-calling-agent)
- [Module 4: YouTube Tool-Calling Agent](#module-4-youtube-tool-calling-agent)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Run](#run)
- [Tests](#tests)
- [Project Structure](#project-structure)

## Module 1: Math and Wikipedia Agent

A LangChain agent that can search Wikipedia and perform arithmetic using dedicated tools:

- addition;
- multiplication;
- subtraction;
- division;
- Wikipedia search.

The example script asks four questions about country populations and combines the retrieved information with arithmetic calculations.

## Module 2: LLM-Powered Data Science

**DataWizard** is an interactive assistant for analyzing local CSV files. It can:

- discover available CSV files;
- load and cache DataFrames;
- show dimensions, columns, and data types;
- run `head`, `tail`, `describe`, and `info`;
- train a `RandomForestClassifier`;
- train a `RandomForestRegressor`.

The example datasets are in `module-2/`:

- `classification-dataset.csv`;
- `regression-dataset.csv`.

The classification model returns accuracy. The regression model returns R² and mean squared error.

## Module 3: Interactive Tool-Calling Agent

Module 3 implements an agent that decides when to call tools, passes the model-provided arguments, and uses the conversation history to generate a final response.

Available tools:

- `add`: adds two integers;
- `subtract`: subtracts two integers;
- `multiply`: multiplies two integers;
- `calculate_tip`: calculates a tip amount.

The agent can process multiple tool calls in a single run and maintains context with `HumanMessage`, `AIMessage`, and `ToolMessage`.

## Module 4: YouTube Tool-Calling Agent

This module provides an interactive agent that uses tools to search and analyze YouTube videos. It can:

- extract a video ID from common YouTube URLs;
- search for videos by text;
- fetch transcripts in a selected language;
- retrieve metadata and thumbnails;
- list trending videos by region.

The agent supports multi-step tool calls. Access to YouTube data depends on service availability and restrictions on individual videos.

## Prerequisites

- Python 3.10 or later;
- an OpenAI API key;
- access to the model configured in `module-1/llm.py`, `module-2/llm.py`, and `module-4/llm.py`;
- an internet connection for modules that use the OpenAI API, Wikipedia, or YouTube data.

OpenAI API usage may incur separate charges.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root and add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

To log tests to LangSmith, also add:

```env
LANGSMITH_API_KEY=your_langsmith_key_here
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com
```

LangSmith tracing is optional. The endpoint above is for EU workspaces; for US workspaces, use `https://api.smith.langchain.com`. Module-specific `.env` files are also supported as fallbacks.

Keep `.env` private and never commit API keys.

## Run

Run each command from the project root.

### Module 1

```powershell
python module-1/user_prompt.py
```

### Module 2

```powershell
python module-2/user_prompt.py
```

Example prompts:

```text
List the available datasets.
Summarize classification-dataset.csv.
Show the first rows of regression-dataset.csv.
Evaluate classification-dataset.csv using the target column.
Evaluate regression-dataset.csv using the target column.
```

Type `exit` or `quit` to stop DataWizard.

### Module 3

```powershell
python module-3/user_prompt.py
```

Example prompts:

```text
What is 3 plus 2?
What is 10 minus 3?
Multiply 6 by 7.
How much should I tip on a $120 bill at 15%?
```

### Module 4

```powershell
python module-4/user_prompt.py
```

Example prompts:

```text
Summarize this video in English: https://www.youtube.com/watch?v=T-D1OfcDW1M
Search for videos about generative AI.
Show the top three trending videos in the United States with metadata and thumbnails.
```

## Tests

### Module 1

```powershell
cd module-1
python -m pytest -vv test
```

The agent tests call the configured OpenAI model and may incur API charges. The tool tests use mocks for Wikipedia.

### Module 2

The Module 2 tests use local datasets and do not require an API key:

```powershell
python -m pytest -vv module-2/test
```

### Module 3

The tool and tool-calling tests do not require an API key:

```powershell
python -m pytest -vv module-3/test
```

### Module 4

The Module 4 tests validate the tools and agent flow without making real YouTube or OpenAI calls:

```powershell
python -m pytest -vv module-4/test
```

Run the full test suite from the project root:

```powershell
python -m pytest -vv
```

## Project Structure

```text
.
├── module-1/
│   ├── agent.py                 # creates the agent and registers its tools
│   ├── calculation_tools.py     # arithmetic tools
│   ├── wikipedia_tool.py        # Wikipedia search
│   ├── llm.py                   # model configuration
│   ├── user_prompt.py           # example prompts and entry point
│   └── test/                    # agent and tool tests
├── module-2/
│   ├── agent.py                 # creates DataWizard
│   ├── data_tools.py            # CSV discovery and analysis
│   ├── llm.py                   # model configuration
│   ├── user_prompt.py           # interactive interface
│   ├── classification-dataset.csv
│   ├── regression-dataset.csv
│   └── test/                    # offline data and model tests
├── module-3/
│   ├── agent.py                 # manual tool-calling agent
│   ├── llm.py                   # model configuration
│   ├── tools.py                 # arithmetic and tip tools
│   ├── user_prompt.py           # interactive interface
│   └── test/                    # offline agent and tool tests
└── module-4/
    ├── agent.py                 # agent with iterative tool calls
    ├── llm.py                   # model configuration
    ├── youtube_tools.py         # YouTube search and video tools
    ├── user_prompt.py           # interactive interface
    └── test/                    # offline agent and tool tests
```

## Progress

- [x] Module 1 — math and Wikipedia agent;
- [x] Module 2 — CSV analysis and model evaluation;
- [x] Module 3 — interactive tool-calling agent;
- [x] Module 4 — YouTube tool-calling agent;
- [ ] Upcoming course modules.
