from unittest.mock import Mock, patch
from llmctl.providers.groq_provider import GroqProvider
from llmctl.providers.gemini_provider import GeminiProvider        

def test_groq_generate():
    with patch("llmctl.providers.groq_provider.Groq") as MockGroq:
        mock_client = MockGroq.return_value
        mock_response = Mock()
        mock_response.choices = [Mock(message=Mock(content="Hello from mock!"))]
        mock_response.usage = Mock(prompt_tokens=10, completion_tokens=5)
        mock_client.chat.completions.create.return_value = mock_response

        provider = GroqProvider(model="test-model", api_key="fake-key")
        result = provider.generate("test prompt")

        assert result["text"] == "Hello from mock!"
        assert result["input_tokens"] == 10
        assert result["output_tokens"] == 5
        assert result["model"] == "test-model"

def test_gemini_generate():
    with patch("llmctl.providers.gemini_provider.genai") as mock_genai:
        mock_client = mock_genai.Client.return_value
        mock_response = Mock()
        mock_response.text = "Hello from Gemini mock!"
        mock_response.usage_metadata = Mock(prompt_token_count=12, candidates_token_count=6)
        mock_client.models.generate_content.return_value = mock_response
        provider = GeminiProvider(model="test-model", api_key="fake-key")
        result = provider.generate("test prompt")
        assert result["text"] == "Hello from Gemini mock!"
        assert result["input_tokens"] == 12
        assert result["output_tokens"] == 6
        assert result["model"] == "test-model"