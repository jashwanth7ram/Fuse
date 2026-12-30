from functools import lru_cache

from langchain_openai import ChatOpenAI

from fuse.config import get_settings


@lru_cache
def get_model() -> ChatOpenAI:
    settings = get_settings()

    return ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
        base_url = settings.base_url,
        streaming=True
    )

