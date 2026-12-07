# IBM Building AI Agents

An ongoing learning project documenting my progress through IBM's Building AI Agents training. Each module adds a new concept or capability.

## Module 1: Math and Wikipedia Agent

A LangChain agent that can search Wikipedia and use tools to add, subtract, multiply, and divide numbers.

## Setup

Requires Python and an OpenAI API key with access to the model configured in `module-1/llm.py`. API usage may incur separate charges.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create `module-1/.env` and add your OpenAI key. Add a LangSmith key if you want to log the annotated tests to LangSmith:

```env
OPENAI_API_KEY=your_api_key_here
LANGSMITH_API_KEY=your_langsmith_key_here
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com
```

LangSmith tracing is optional. The endpoint shown is for EU workspaces; use the endpoint for your LangSmith workspace region (US default: `https://api.smith.langchain.com`). Keep `.env` private; do not commit API keys.

## Run

From the project root:

```powershell
python module-1/user_prompt.py
```

## Project structure

- `module-1/agent.py` — builds the agent and registers its tools.
- `module-1/calculation_tools.py` — arithmetic tools.
- `module-1/wikipedia_tool.py` — Wikipedia search tool.
- `module-1/user_prompt.py` — sample prompts and entry point.
- `module-1/llm.py` — OpenAI model and API key configuration.
- `module-1/test/` — calculation, Wikipedia, and agent tests.

## Tests

From the project root:

```powershell
cd module-1
python -m pytest -vv test
```

The agent tests call the configured OpenAI model and may incur API charges. LangSmith logging is optional.

## Progress

Current: Module 1 — math and Wikipedia tools. More modules will be added as I continue the training.

