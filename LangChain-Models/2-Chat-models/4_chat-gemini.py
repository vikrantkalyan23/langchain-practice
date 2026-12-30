from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

try:
    result = model.invoke("What is the capital of Haryana")

    response = result.content

    if isinstance(response, list):
        response = next(
            (
                block["text"]
                for block in response
                if block.get("type") == "text"
            ),
            ""
        )

    print(response)
except Exception as e:
    print("Error : ",e)