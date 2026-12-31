from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

model = HuggingFaceEmbeddings(model="ibm-granite/granite-embedding-small-english-r2")

try:
    doc = "My name is Vikrant"
    result = model.embed_query(doc)

    print(result)
except Exception as e:
    print("Error : ",e)