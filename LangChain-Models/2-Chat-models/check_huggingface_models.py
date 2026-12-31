
import os

from dotenv import load_dotenv
from huggingface_hub import HfApi
from huggingface_hub.errors import HfHubHTTPError

load_dotenv()

api_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

if not api_token:
    raise ValueError("Hugging Face API token missing in .env")

api = HfApi(token=api_token)

try:
    models = api.list_models(
        inference_provider="all",
        pipeline_tag="text-generation",
        sort="downloads",
        limit=30
    )

    print("\nAvailable Text Generation Models:\n")

    for index, model in enumerate(models, start=1):
        print(f"{index}. {model.id}")

except HfHubHTTPError as e:
    print(f"Hugging Face API Error: {e}")

except Exception as e:
    print(f"Unexpected Error: {type(e).__name__}: {e}")
