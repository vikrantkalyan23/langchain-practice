from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-small",dimensions=32)

try:
    result = embeddings.embed_query("My name is Vikrant")

    print(str(result))
except Exception as e:
    print("Error : ",e)