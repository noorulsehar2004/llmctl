import os
from dotenv import load_dotenv
from llmctl.batch import create_gemini_batch

load_dotenv()
api_key = os.environ["GEMINI_API_KEY"]

prompts = [
    "What is the capital of Pakistan?",
    "What is the capital of Japan?",
    "What is the capital of Turkey?",
]

try:
    job = create_gemini_batch(api_key, "gemini-2.5-flash", prompts)
    print(f"Job name: {job.name}")
    print(f"Job state: {job.state}")
except Exception as e:
    print(f"FULL ERROR: {e}")
    print(f"ERROR TYPE: {type(e)}")
    if hasattr(e, 'details'):
        print(f"DETAILS: {e.details}")
