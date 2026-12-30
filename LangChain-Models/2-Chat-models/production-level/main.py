
from app.services.chat_service import ChatService
from app.logger import setup_logger

from openai import (
    RateLimitError,
    AuthenticationError,
    APIConnectionError,
    APITimeoutError,
    BadRequestError,
)


logger = setup_logger(__name__)


def main():

    chat_service = ChatService()

    prompt = "What is the name of Prime Minister of India?"

    try:

        response = chat_service.generate_response(prompt)

        print("\nAI Response:\n")
        print(response)

    except AuthenticationError:
        print("Error: Invalid API credentials.")

    except RateLimitError:
        print("Error: API quota exhausted or rate limit reached.")

    except APITimeoutError:
        print("Error: OpenAI request timed out.")

    except APIConnectionError:
        print("Error: Unable to connect to OpenAI.")

    except BadRequestError:
        print("Error: Invalid request sent to OpenAI.")

    except Exception:
        logger.exception("Application execution failed")
        print("Error: Something went wrong. Check application logs.")


if __name__ == "__main__":
    main()
