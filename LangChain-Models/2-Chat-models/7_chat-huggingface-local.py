from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFacePipeline.from_model_id(model_id="shitshow123/tinylamma-20000", task="text-generation")

model = ChatHuggingFace(llm=llm)

try:
    result = model.invoke("What is the capital of America?")
    print(result.content)
except Exception as e:
    print("Error : ",e)
    
    
""""
    # Where will the model files be downloaded?
    
   On macOS, the default Hugging Face cache directory is:
    ~/.cache/huggingface/hub/
    
    # How to check downloaded model files
    hf cache ls
    
    # To inspect the model cache:
    ls -lah ~/.cache/huggingface/hub/models-name/
    
    # You can also check the total size:
    du -sh ~/.cache/huggingface/hub/models-name/
    
    # you change the download location in .env
    HF_HOME=/Users/your-user/AI-Models/huggingface
    
    # Alternatively, use cache_dir in from_model_id():
    
        llm = HuggingFacePipeline.from_model_id(
        model_id="ddy0126/tinylama-Fine-tuned",
        task="text-generation",
        cache_dir="/Users/your-user/AI-Models",
        pipeline_kwargs={
            "max_new_tokens": 100
        }
    )
    
    
"""

 