
import os
from dotenv import load_dotenv
from huggingface_hub import login

# Load environment variables
load_dotenv()

# Get Hugging Face token
token = os.getenv("HF_TOKEN")

if token:
    login(token=token)
    print("Hugging Face connected successfully!")
else:
    print("Token not found. Check your .env file.")
