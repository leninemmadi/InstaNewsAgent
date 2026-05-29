"""NewsAPI wrapper.

Provides ``fetch_newsapi(query, api_key, page_size=5)`` which contacts https://newsapi.org/v2/everything
and returns a list of article dicts with ``title``, ``url``, ``publishedAt``, ``description``.
"""

import os
import requests
from typing import List, Dict


def fetch_newsapi(query: str, api_key: str = None, page_size: int = 5) -> List[Dict[str, str]]:
    """Fetch news articles from NewsAPI.org.

    Args:
        query: Search term or keyword.
        api_key: NewsAPI key (defaults to ``NEWSAPI_KEY`` env var).
        page_size: Number of results to return (default 5).
    Returns:
        List of article dictionaries.
    """
    if api_key is None:
        api_key = os.getenv("NEWSAPI_KEY")
    if not api_key:
        raise ValueError("NEWSAPI_KEY not provided in environment or argument")
    endpoint = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "pageSize": page_size,
        "apiKey": api_key,
        "language": "en",
        "sortBy": "publishedAt"
    }
    resp = requests.get(endpoint, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    articles = []
    for item in data.get("articles", []):
        articles.append({
            "title": item.get("title", ""),
            "link": item.get("url", ""),
            "published": item.get("publishedAt", ""),
            "summary": item.get("description", "")
        })
    return articles
