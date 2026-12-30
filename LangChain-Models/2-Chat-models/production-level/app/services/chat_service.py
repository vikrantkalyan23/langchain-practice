
from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    BadRequestError,
    RateLimitError,
    APITimeoutError,
)

from app.models.chat_model import get_chat_model
from app.logger import setup_logger


logger = setup_logger(__name__)


class ChatService:

    def __init__(self):

        self.model = get_chat_model()

    def generate_response(self, prompt: str) -> str:

        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        try:

            logger.info("Generating AI response")

            result = self.model.invoke(prompt)

            logger.info("AI response generated successfully")

            return result.content

        
        except AuthenticationError:
            logger.error("OpenAI authentication failed")
            raise

        except RateLimitError:
            logger.error(
                "OpenAI quota exhausted or rate limit reached"
            )
            raise

        except APITimeoutError:
            logger.warning("OpenAI request timed out")
            raise

        except APIConnectionError:
            logger.warning("OpenAI connection failed")
            raise

        except BadRequestError:
            logger.error("Invalid OpenAI request")
            raise

        except APIStatusError:
            logger.exception("Unexpected OpenAI API status error")
            raise

        except Exception:
            logger.exception("Unexpected chat service error")
            raise
            
