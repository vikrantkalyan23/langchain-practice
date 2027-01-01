from langchain_google_genai import GoogleGenerativeAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from dotenv import load_dotenv


load_dotenv()

model = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2",dimensions=300)

try:
    documents = [
    "I love programming in Python.",
    "Python is my favorite programming language.",
    "I enjoy developing software applications.",
    "Machine learning is transforming technology.",
    "Artificial intelligence is changing the world.",
    "I like playing cricket with my friends.",
    "Football is a popular sport worldwide.",
    "I enjoy reading books in my free time.",
    "Reading helps improve knowledge and creativity.",
    "I am learning how to build AI applications."
    ]
    document_embedding=model.embed_documents(documents)
    query = ["Tell me about famous game"]
    query_embedding =model.embed_query(query)

    scores = cosine_similarity([query_embedding],document_embedding)[0]
    index, score = sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]
    
    print(query)
    print(documents[index])
    print("Similarity Score is : ",score)

except Exception as e:
    print("Error : ",e)