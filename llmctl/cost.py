
# Prices are per 1 million tokens, in USD
PRICING = {
    "openai/gpt-oss-120b": {"input": 0.15, "output": 0.60, "cached_input": 0.075},
    "gemini-2.5-flash": {"input": 0.30, "output": 2.50, "cached_input": 0.03},
}

def calculate_cost(model: str, input_tokens: int, output_tokens: int, cached_tokens: int = 0) -> float:
    if model not in PRICING:
        raise ValueError(f"No pricing data for model: {model}")

    rates = PRICING[model]
    regular_input_tokens = input_tokens - cached_tokens

    regular_input_cost = (regular_input_tokens / 1_000_000) * rates["input"]
    cached_input_cost = (cached_tokens / 1_000_000) * rates["cached_input"]
    output_cost = (output_tokens / 1_000_000) * rates["output"]

    return regular_input_cost + cached_input_cost + output_cost
    
    