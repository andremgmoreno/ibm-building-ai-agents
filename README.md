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

Create `module-1/.env` and add your key:

```env
OPENAI_API_KEY=your_api_key_here
```

Keep `.env` private; do not commit your API key.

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

## Progress

Current: Module 1 — math and Wikipedia tools. More modules will be added as I continue the training.

