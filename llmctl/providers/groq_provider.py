from groq import Groq
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import groq
from .base import Provider

class GroqProvider(Provider):
    def __init__(self, model: str, api_key: str):
        super().__init__(model, api_key)
        self.client = Groq(api_key=api_key)

    @retry(
        stop=stop_after_attempt(3),         
        wait=wait_exponential(multiplier=1, min=2, max=10),  
        retry=retry_if_exception_type((groq.APIConnectionError, groq.RateLimitError))
    )
    def generate(self, prompt: str) -> dict:
        response = self.client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=self.model,
        )
        return {
            "text": response.choices[0].message.content,
            "input_tokens": response.usage.prompt_tokens,
            "output_tokens": response.usage.completion_tokens,
            "model": self.model,
            "cached_tokens": response.usage.prompt_tokens_details.cached_tokens if response.usage.prompt_tokens_details else 0,
        }

    def stream(self, prompt: str):
        stream = self.client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=self.model,
            stream=True,
        )
        for chunk in stream:
            content = chunk.choices[0].delta.content
            if content:
                yield content

    @property
    def name(self) -> str:
        return "groq"