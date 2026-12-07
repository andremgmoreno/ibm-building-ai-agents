from datetime import timedelta

from langchain.tools import tool
from langchain_community.utilities import WikipediaAPIWrapper
from requests.exceptions import JSONDecodeError


_wikipedia_api = WikipediaAPIWrapper(top_k_results=1)
_wikipedia_api.wiki_client.set_user_agent(
    "ibm-building-ai-agents/1.0 (LangChain Wikipedia search)"
)
_wikipedia_api.wiki_client.set_rate_limiting(True, min_wait=timedelta(seconds=1))
_wikipedia_api.wiki_client.API_URL = _wikipedia_api.wiki_client.API_URL.replace(
    "http://", "https://", 1
)


@tool
def search_wikipedia(query: str) -> str:
    """Search Wikipedia for factual information about a topic."""
    try:
        return _wikipedia_api.run(query)
    except JSONDecodeError:
        return "Wikipedia returned an invalid response. Please retry the query later."
