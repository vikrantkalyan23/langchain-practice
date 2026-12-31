from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0.7,
    max_retries=2,
    timeout=30
)

try:
    result = model.invoke("What is the capital of Haryana")

    print(result.content)
except Exception as e:
    print("Error : ", e)