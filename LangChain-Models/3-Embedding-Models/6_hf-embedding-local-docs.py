from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

model = HuggingFaceEmbeddings(model="ibm-granite/granite-embedding-small-english-r2")

try:
    doc = ["My name is Vikrant", "I lives in Chandigarh","Chandigarh is the capital of Punjab and Haryana"]
    result = model.embed_documents(doc)

    # print(result)
    i=1
    for a in result:
        print("Embedding : ",i)
        print(a)
        i=i+1
        
except Exception as e:
    print("Error : ",e)