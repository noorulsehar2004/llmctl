from google import genai
from google.genai import errors
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from .base import Provider
class GeminiProvider(Provider):
    def __init__(self, model: str, api_key: str):
        super().__init__(model, api_key)
        self.client = genai.Client(api_key=api_key)

    @retry(
        stop=stop_after_attempt(3),          
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type(errors.APIError)  
    )
    def generate(self, prompt: str) -> dict:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )
        return {
            "text": response.text,
            "input_tokens": response.usage_metadata.prompt_token_count,
            "output_tokens": response.usage_metadata.candidates_token_count,
            "model": self.model,
            "cached_tokens": getattr(response.usage_metadata, "cached_content_token_count", 0) or 0,
        }

    def stream(self, prompt: str):
        stream = self.client.models.generate_content_stream(
            model=self.model,
            contents=prompt,
        )
        for chunk in stream:
            if chunk.text:
                yield chunk.text

    @property
    def name(self) -> str:
        return "gemini"