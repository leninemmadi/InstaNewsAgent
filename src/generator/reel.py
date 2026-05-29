"""Instagram Reel script generator.

Provides ``generate_reel_script(article)`` which returns a short script (string) of roughly
30‑60 seconds consisting of:
- Hook (3 seconds)
- Brief story summary
- Why it matters
- Call‑to‑action (CTA)
"""

from typing import Dict


def generate_reel_script(article: Dict[str, str]) -> str:
    """Generate a 30‑60 second Reel script for an article.
    """
    title = article.get("title", "[No title]")
    summary = article.get("summary", article.get("description", ""))
    url = article.get("link", article.get("url", ""))
    # Very terse placeholders – replace with proper pacing logic later.
    hook = f"What just happened could change the way we see {title.split()[0] if title else 'this'}..."
    body = f"In brief: {summary[:150]}..."
    why = "Why it matters: (insert cultural / societal relevance)"
    cta = f"Read more at {url} – save & share!"
    return "\n".join([hook, body, why, cta])
