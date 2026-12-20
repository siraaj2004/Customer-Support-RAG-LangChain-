from support_agent.config import MODEL_NAME, OPENROUTER_API_KEY

_llm = None


def get_llm():
    """Return the OpenRouter LLM, or None when no key is configured."""
    global _llm
    if not OPENROUTER_API_KEY:
        return None
    if _llm is None:
        from langchain_openai import ChatOpenAI
        _llm = ChatOpenAI(model=MODEL_NAME, api_key=OPENROUTER_API_KEY,
                          base_url="https://openrouter.ai/api/v1", temperature=0)
    return _llm
