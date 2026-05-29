"""Instagram carousel generator.

Provides ``generate_carousel_slides(article)`` that returns a list of five slide
 dictionaries, each containing ``title``, ``subtitle`` and optional ``image_url``.
The slides follow the specification:
1. Attention‑grabbing headline
2. Key facts
3. Background / context
4. Why it matters
5. Takeaway & CTA
"""

from typing import Dict, List


def generate_carousel_slides(article: Dict[str, str]) -> List[Dict[str, str]]:
    """Create a 5‑slide carousel representation for Instagram.
    """
    title = article.get("title", "[No title]")
    summary = article.get("summary", article.get("description", ""))
    url = article.get("link", article.get("url", ""))
    # Simple placeholders – replace with richer extraction later.
    slides = [
        {"title": f"{title}", "subtitle": "Why you should care", "image_url": ""},
        {"title": "Key Facts", "subtitle": "- Fact 1\n- Fact 2", "image_url": ""},
        {"title": "Background", "subtitle": summary[:200] + "...", "image_url": ""},
        {"title": "Why It Matters", "subtitle": "(insert cultural / societal impact)", "image_url": ""},
        {"title": "Takeaway & CTA", "subtitle": f"Read more 👉 {url}\nSave & share!", "image_url": ""},
    ]
    return slides
