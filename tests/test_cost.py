import pytest
from llmctl.cost import calculate_cost

def test_calculate_cost_gemini():
    cost = calculate_cost("gemini-2.5-flash", 79, 48)
    assert cost == 0.0001437

def test_calculate_cost_unknown_model_raises_error():
    with pytest.raises(ValueError):
        calculate_cost("fake-model-xyz", 10, 10)

def test_calculate_cost_with_cached_tokens():
    # regular input = 1000 - 500 = 500 tokens @ $0.15/M = $0.000075
    # cached input = 500 tokens @ $0.075/M = $0.0000375
    # output = 200 tokens @ $0.60/M = $0.00012
    # total = $0.0002325
    cost = calculate_cost("openai/gpt-oss-120b", input_tokens=1000, output_tokens=200, cached_tokens=500)
    assert cost == 0.0002325