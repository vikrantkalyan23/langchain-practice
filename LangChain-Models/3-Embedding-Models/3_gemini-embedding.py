from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2",dimensions=32)

try:
    result = embeddings.embed_query("My name is Vikrant")

    print(str(result))
except Exception as e:
    print("Error : ",e)