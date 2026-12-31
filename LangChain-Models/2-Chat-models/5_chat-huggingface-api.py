from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()

llm = HuggingFaceEndpoint(model="meta-llama/Llama-3.2-3B-Instruct", task="text-generation")

model = ChatHuggingFace(llm=llm)

try:
    result=model.invoke("What is the capital of Haryana")

    print(result.content)
except Exception as e:
    print("Error : ",e)