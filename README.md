# llmctl — Multi-Provider LLM CLI

A command-line tool for interacting with multiple LLM providers (Groq and Gemini) through a single, unified interface. Supports single queries, side-by-side comparisons, streaming, retries, cost tracking, and prompt caching.

## Features

- **Multi-provider support**: Groq and Gemini behind one interface
- **Retries with backoff**: automatically retries transient errors using `tenacity`, without retrying permanent failures like bad API keys
- **Streaming**: prints responses as they're generated
- **Cost tracking**: calculates and logs per-call cost based on real provider pricing, including cached-token rates
- **Usage logging**: every call is logged to `usage_log.jsonl`
- **Compare mode**: send one prompt to both providers and see output, speed, and cost side by side

## Why these models?

- **Groq (`openai/gpt-oss-120b`)**: chosen for raw inference speed. Groq's custom hardware runs this model much faster than typical GPU-based APIs. Also has a generous free tier and low per-token cost. Originally started with `llama-3.3-70b-versatile`, but switched after Groq deprecated it mid-project.
- **Gemini (`gemini-2.5-flash`)**: chosen for its large context window and to get a genuinely different provider architecture for meaningful comparison. Also supports automatic prompt caching, which discounts repeated prompt prefixes.

Together, these two providers offer a real contrast in speed, cost, and context-window tradeoffs, useful for demonstrating `--compare` mode meaningfully.

## Setup

1. Install [uv](https://docs.astral.sh/uv/) if you don't already have it.
2. Clone this repo and install dependencies:
```powershell
   uv sync
```
3. Create a `.env` file in the project root with your API keys:
GROQ_API_KEY=paste your copied groq key here
GEMINI_API_KEY=paste your gemini key here

Get a Groq key at [console.groq.com](https://console.groq.com), and a Gemini key at [aistudio.google.com/apikey](https://aistudio.google.com/apikey).

## Usage

**Ask a single provider:**
```powershell
python -m llmctl.cli ask "What is the capital of France?" --provider groq
python -m llmctl.cli ask "What is the capital of France?" --provider gemini
```

**Compare both providers side by side:**
```powershell
python -m llmctl.cli compare "What is the capital of France?"
```

## Running tests

```powershell
pytest -v
```

Tests use mocked API calls — no real API keys or network access required.

## Cost & usage logs

Every call to `ask` or `compare` appends an entry to `usage_log.jsonl`, e.g.:
```json
{"timestamp": "2026-07-07T06:11:08+00:00", "model": "openai/gpt-oss-120b", "input_tokens": 78, "output_tokens": 43, "cost": 3.75e-05, "cached_tokens": 0}
```

## Known limitations

- **Batching**: batch submission code exists for both providers (`llmctl/batch.py`) and correctly formats and submits requests, but both Groq and Gemini's batch APIs require a paid/billing-enabled account tier not available on the free-tier keys used for this project.
- **Model deprecation**: originally built against `llama-3.3-70b-versatile`, which Groq deprecated mid-project. Switched to `openai/gpt-oss-120b`, the currently recommended replacement.

## Notes on caching

Prompt caching in this project relies entirely on each provider's server side caching as KV cache reuse on Groq/Gemini's infrastructure, this tool doesn't implement caching itself. It detects cache hits via the `cached_tokens` field in each provider's API response and prices them at the provider's documented discount rate.

## Project structure
llmctl/          # this is project root
├── llmctl/      
│   ├── __init__.py
│   ├── __pycache__/    #auto-generated, gitignored
│   ├── batch.py
│   ├── cli.py
│   ├── cost.py
│   ├── logger.py
│   └── providers/
│       ├── __init__.py
│       ├── __pycache__/   #auto-generated, gitignored
│       ├── base.py
│       ├── gemini_provider.py
│       └── groq_provider.py
├── tests/
│   ├── __init__.py
│   ├── __pycache__/     #auto-generated, gitignored
│   ├── test_cost.py
│   └── test_providers.py
├── .venv/                 #gitignored includes virtual environment
├── .pytest_cache/         #(gitignored)
├── .env                   #gitignored includes has real api keys
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── README.md                    
│
├── main.py        #unused default file from uv init
├── quick_test.py  
├── stream_demo.py   #streaming with timestamp
├── test_batch_build.py   #batch job submission      
├── test_cache_check.py   
├── test_batch.jsonl     #gitignore 
└── usage_log.jsonl     #gitignore

