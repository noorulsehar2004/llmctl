from abc import ABC, abstractmethod

class Provider(ABC):
    def __init__(self, model: str, api_key: str):
        self.model=model
        self.api_key=api_key
        pass

    @abstractmethod
    def generate(self, prompt: str) -> dict:
        """
        Send prompt to the LLM and return a dict like:
        {
            "text": ...,
            "input_tokens": ...,
            "output_tokens": ...,
            "model": ...,
        }
        """
        pass 

    @abstractmethod
    def stream(self, prompt: str):
        """
        Generator that yields text chunks as they arrive from the API.
        """
        pass  

    @property
    def name(self) -> str:
        
        return "override_this_in_subclass"