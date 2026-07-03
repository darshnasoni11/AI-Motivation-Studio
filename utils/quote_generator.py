"""
Optional live-AI layer. If an ANTHROPIC_API_KEY environment variable is
present, quotes are generated live via the Anthropic API. Otherwise the
app silently falls back to the offline template engine in data/quotes.py,
so the product works great with zero configuration.
"""

import os
import sys

_ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT_DIR not in sys.path:
    sys.path.insert(0, _ROOT_DIR)
from data.quotes import generate_quote as offline_generate_quote


def _try_live_generation(category: str):
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return None
    try:
        import anthropic

        client = anthropic.Anthropic(api_key=api_key)
        prompt = (
            f"Write one short, punchy, original motivational quote for a "
            f"{category}. Under 25 words. No quotation marks, no author "
            f"attribution, no preamble — return only the quote text."
        )
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=100,
            messages=[{"role": "user", "content": prompt}],
        )
        text = "".join(
            block.text for block in response.content if block.type == "text"
        ).strip()
        return text or None
    except Exception:
        return None


def generate(category: str) -> str:
    live = _try_live_generation(category)
    if live:
        return live
    return offline_generate_quote(category)
