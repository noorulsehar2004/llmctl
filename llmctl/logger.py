import json
from datetime import datetime, timezone

LOG_FILE="usage_log.jsonl"
def log_usage(model: str, input_tokens: int, output_tokens: int, cost: float, cached_tokens: int=0):
    entry={
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "model": model,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cost": cost,
        "cached_tokens": cached_tokens,
    }
    with open (LOG_FILE, "a") as f:
        f.write(json.dumps(entry)+"\n")