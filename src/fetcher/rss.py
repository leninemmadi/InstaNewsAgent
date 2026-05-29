"""RSS feed fetcher.

Provides a simple function ``fetch_rss(url)`` that returns a list of dictionaries with the fields:
    - ``title``
    - ``link``
    - ``published``
    - ``summary``

Uses the ``feedparser`` library.
"""

import feedparser
from typing import List, Dict


def fetch_rss(url: str) -> List[Dict[str, str]]:
    """Fetch and parse an RSS feed.

    Args:
        url: URL of the RSS feed.
    Returns:
        List of article dictionaries containing ``title``, ``link``, ``published`` and ``summary``.
    """
    parsed = feedparser.parse(url)
    articles = []
    for entry in parsed.entries:
        articles.append({
            "title": entry.get("title", ""),
            "link": entry.get("link", ""),
            "published": entry.get("published", ""),
            "summary": entry.get("summary", "")
        })
    return articles
