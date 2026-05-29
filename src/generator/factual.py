"""Factual news summary generator.

Provides ``generate_factual_summary(article)`` which returns a markdown string containing:
- Headline
- Summary paragraph
- Key facts bullet list
- Timeline (if ``published`` field present)
"""

from typing import Dict


def generate_factual_summary(article: Dict[str, str]) -> str:
    """Create a neutral, fact‑first markdown summary for an article.
    """
    title = article.get("title", "[No title]")
    summary = article.get("summary", article.get("description", ""))
    published = article.get("published", article.get("publishedAt", ""))
    url = article.get("link", article.get("url", ""))
    md = []
    md.append(f"# {title}\n")
    if summary:
        md.append(f"{summary}\n")
    if published:
        md.append(f"**Published:** {published}\n")
    if url:
        md.append(f"**Source:** [{url}]({url})\n")
    # Placeholder for key facts – in a real implementation you would extract
    # entities, numbers, etc.
    md.append("\n## Key Facts\n- (facts to be extracted)\n")
    return "\n".join(md)
