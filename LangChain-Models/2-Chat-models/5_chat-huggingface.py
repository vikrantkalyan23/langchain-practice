from langchain_huggingface import ChatHuggingFace, HuggingFaceEndPoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndPoint(repo_id="TinyLlama/TinyLlama_v1.1",task="text-generation")
