import json
import requests

GROQ_BASE_URL = "https://api.groq.com/openai/v1"
def build_batch_jsonl(prompts: list[str], model: str, filepath: str):
    #turn a list of prompts into a JSONL file Groq batch API expects
    with open(filepath, "w") as f:
        for i, prompt in enumerate(prompts):
            line = {
                "custom_id": f"prompt-{i}",
                "method": "POST",
                "url": "/v1/chat/completions",
                "body": {
                    "model": model,
                    "messages": [{"role": "user", "content": prompt}],
                },
            }
            f.write(json.dumps(line) + "\n")

def upload_batch_file(api_key: str, filepath: str) -> str:
    #Upload the JSONL file to Groq return the file_id
    url = f"{GROQ_BASE_URL}/files"
    headers = {"Authorization": f"Bearer {api_key}"}
    with open(filepath, "rb") as f:
        files = {"file": f}
        data = {"purpose": "batch"}
        response = requests.post(url, headers=headers, files=files, data=data)
    return response.json()["id"]

def create_batch(api_key: str, file_id: str) -> str:
    #Create the batch job, return the batch_id
    url = f"{GROQ_BASE_URL}/batches"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    data = {
        "input_file_id": file_id,
        "endpoint": "/v1/chat/completions",
        "completion_window": "24h",
    }
    response = requests.post(url, headers=headers, json=data)
    return response.json()["id"]

def check_batch_status(api_key: str, batch_id: str) -> dict:
    #Check the status of a batch job
    url = f"{GROQ_BASE_URL}/batches/{batch_id}"
    headers = {"Authorization": f"Bearer {api_key}"}
    response = requests.get(url, headers=headers)
    return response.json()

def upload_batch_file(api_key: str, filepath: str) -> str:
    #Upload the JSONL file to Groq, return the file_id
    url = f"{GROQ_BASE_URL}/files"
    headers = {"Authorization": f"Bearer {api_key}"}
    with open(filepath, "rb") as f:
        files = {"file": f}
        data = {"purpose": "batch"}
        response = requests.post(url, headers=headers, files=files, data=data)
    print("DEBUG - Full response:", response.json())
    return response.json()["id"]

from google import genai

def create_gemini_batch(api_key: str, model: str, prompts: list[str]):
    #Submit a batch job to Gemini using inline requests, return the batch job object
    client = genai.Client(api_key=api_key)
    inline_requests = [
        {"contents": [{"parts": [{"text": prompt}], "role": "user"}]}
        for prompt in prompts
    ]

    batch_job = client.batches.create(
        model=model,
        src=inline_requests,
        config={"display_name": "llmctl-batch-job"},
    )
    return batch_job

def check_gemini_batch_status(api_key: str, job_name: str):
    #Check the status of a Gemini batch job
    client = genai.Client(api_key=api_key)
    job = client.batches.get(name=job_name)
    return job