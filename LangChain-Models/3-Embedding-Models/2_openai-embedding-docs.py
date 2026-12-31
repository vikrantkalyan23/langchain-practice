from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-small",dimensions=32)

documents=["My name is Vikrant", "I lives in Chandigarh","Chandigarh is the capital of Punjab and Haryana"]
try:
    result = embeddings.embed_documents(documents)

    print(str(result))
except Exception as e:
    print("Error : ",e)