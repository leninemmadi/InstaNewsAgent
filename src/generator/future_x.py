"""Future‑X content package generator.

Provides ``generate_future_x_payload(article)`` which returns a JSON‑serialisable dict
containing variants of the content for future platforms (e.g., LinkedIn, X/Twitter,
Telegram, etc.).
"""

from typing import Dict, Any


def generate_future_x_payload(article: Dict[str, str]) -> Dict[str, Any]:
    """Create a catch‑all payload for other platforms.

    The payload includes:
    - ``tweet`` (max 280 characters)
    - ``linkedin_post`` (long‑form)
    - ``telegram_summary`` (short markdown)
    - ``quote`` (a memorable quote‑style snippet)
    """
    title = article.get("title", "[No title]")
    summary = article.get("summary", article.get("description", ""))
    url = article.get("link", article.get("url", ""))
    # Simple truncations for example purposes.
    tweet = f"{title}: {summary[:200]}… {url}"[:280]
    linkedin = f"## {title}\n\n{summary}\n\nRead more: {url}"
    telegram = f"*{title}*\n{summary[:300]}…\n{url}"
    quote = f"\"{title}\" – a story worth sharing."
    return {
        "tweet": tweet,
        "linkedin_post": linkedin,
        "telegram_summary": telegram,
        "quote": quote,
    }
