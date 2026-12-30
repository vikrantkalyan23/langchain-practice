
from langchain_openai import ChatOpenAI

from app.config import get_settings
from app.logger import setup_logger


logger = setup_logger(__name__)


def get_chat_model() -> ChatOpenAI:

    settings = get_settings()

    logger.info(
        "Initializing chat model: %s",
        settings.OPENAI_MODEL
    )

    return ChatOpenAI(
        model=settings.OPENAI_MODEL,
        api_key=settings.OPENAI_API_KEY.get_secret_value(),
        temperature=settings.OPENAI_TEMPERATURE,
        timeout=settings.OPENAI_TIMEOUT,
        max_retries=settings.OPENAI_MAX_RETRIES,
    )
