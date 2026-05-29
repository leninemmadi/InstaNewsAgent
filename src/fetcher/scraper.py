"""HTML scraper for news sites without RSS or API.

Provides ``scrape_url(url)`` that returns a minimal dict with ``title`` and ``content`` extracted via BeautifulSoup.
"""

import requests
from bs4 import BeautifulSoup
from typing import Dict


def scrape_url(url: str) -> Dict[str, str]:
    """Fetch a page and extract a title and plain‑text body.

    This is a very basic implementation – for production you would add
    site‑specific selectors, error handling, and possibly readability
    algorithms. The function returns a dict with ``title`` and ``content``.
    """
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""
    # Very naive extraction of paragraphs
    paragraphs = [p.get_text(strip=True) for p in soup.find_all("p")]
    content = "\n\n".join(paragraphs)
    return {"title": title, "content": content}
