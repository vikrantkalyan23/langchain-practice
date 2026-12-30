from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model='gpt-5.4-mini')
try:
    result = llm.invoke("What is the name of Prime Minister of India")
    print(result)
    
except Exception as e:
    print("Error : ", e)
    