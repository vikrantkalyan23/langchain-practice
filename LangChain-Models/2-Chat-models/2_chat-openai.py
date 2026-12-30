
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from openai import RateLimitError, AuthenticationError

load_dotenv()

model = ChatOpenAI(
    model="gpt-5.4-mini",
    temperature=0.7
)

try:
    result = model.invoke(
        "What is the name of Prime Minister of India?"
    )

    print(result.content) 

except RateLimitError as e:
    print("API quota or credits exhausted:", e)

except AuthenticationError as e:
    print("Invalid API key:", e)

except Exception as e:
    print("Something went wrong:", e)
