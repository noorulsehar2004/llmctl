import os
import time
import click
from dotenv import load_dotenv
from llmctl.providers.groq_provider import GroqProvider
from llmctl.providers.gemini_provider import GeminiProvider
from llmctl.cost import calculate_cost
from llmctl.logger import log_usage
load_dotenv()
PROVIDER_MAP = {
    "groq": (GroqProvider, "openai/gpt-oss-120b"),
    "gemini": (GeminiProvider, "gemini-2.5-flash"),
}
@click.group()
def cli():
    pass

@cli.command()
@click.argument("prompt")
@click.option("--provider", default="groq", type=click.Choice(["groq", "gemini"]), help="Which provider to use")
def ask(prompt, provider):
    """Send a prompt to a single LLM provider and print the response."""
    provider_class, default_model = PROVIDER_MAP[provider]
    api_key = os.environ[f"{provider.upper()}_API_KEY"]
    llm = provider_class(model=default_model, api_key=api_key)
    result = llm.generate(prompt)
    click.echo(result["text"])
    cost = calculate_cost(result["model"], result["input_tokens"], result["output_tokens"], result["cached_tokens"])
    log_usage(result["model"], result["input_tokens"], result["output_tokens"], cost, result["cached_tokens"])
    click.echo(f"\n--- {result['model']} | {result['input_tokens']} in / {result['output_tokens']} out | ${cost:.6f} ---")


@cli.command()             
@click.argument("prompt")
def compare(prompt):
    "Sends same prompt to all providers and also show results side by side"
    results = []
    for provider_name, (provider_class, default_model) in PROVIDER_MAP.items():
        api_key = os.environ[f"{provider_name.upper()}_API_KEY"]
        llm = provider_class(model=default_model, api_key=api_key)
        start = time.time()
        result = llm.generate(prompt)
        elapsed = time.time() - start

        cost = calculate_cost(result["model"], result["input_tokens"], result["output_tokens"], result["cached_tokens"])
        log_usage(result["model"], result["input_tokens"], result["output_tokens"], cost, result["cached_tokens"])
        results.append({
            "provider":provider_name,
            "model":result["model"],
            "text":result["text"],
            "elapsed":elapsed,
            "cost":cost,
            "input_tokens":result["input_tokens"],
            "output_tokens":result["output_tokens"],
        })

    click.echo(f"\nPrompt: {prompt}\n")
    for r in results:
        preview = r["text"][:200].replace("\n", " ")
        click.echo(f"[{r['provider']}] {r['model']}")
        click.echo(f"  Time: {r['elapsed']:.2f}s | Tokens: {r['input_tokens']} in / {r['output_tokens']} out | Cost: ${r['cost']:.6f}")
        click.echo(f"  Preview: {preview}..")
        click.echo("")

if __name__ == "__main__":
    cli()