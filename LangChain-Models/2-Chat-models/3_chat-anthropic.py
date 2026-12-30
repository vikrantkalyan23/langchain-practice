from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model="claude-fable-5-2")

try:
    result =model.invoke("What is the name of Prime Minister of India?")

    print(result.content)
except Exception as e:
    print("Error : ",e)