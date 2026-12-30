from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = GoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

try:
    result = model.invoke("What is the capital of Haryana")
    print(result)
except Exception as e:
    print("Error : ",e)