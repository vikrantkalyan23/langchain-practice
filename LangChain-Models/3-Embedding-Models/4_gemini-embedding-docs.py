from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2",dimensions=32)

documents=["My name is Vikrant", "I lives in Chandigarh","Chandigarh is the capital of Punjab and Haryana"]
try:
    result = embeddings.embed_documents(documents)

    print(result)
except Exception as e:
    print("Error : ",e)