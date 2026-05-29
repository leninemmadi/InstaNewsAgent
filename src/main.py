"""Main entry point for InstaAgent.

Orchestrates fetching, ranking, content generation, storage, and optional Instagram posting.
"""

import os
from datetime import datetime

# Local imports – the package structure makes these importable when the repo
# root is on ``PYTHONPATH`` (or when running ``python -m src.main``).
from src.fetcher.rss import fetch_rss
from src.fetcher.api import fetch_newsapi
from src.fetcher.scraper import scrape_url
from src.scorer.ranking import rank_articles
from src.generator.factual import generate_factual_summary
from src.generator.editorial import generate_editorial_analysis
from src.generator.carousel import generate_carousel_slides
from src.generator.reel import generate_reel_script
from src.generator.future_x import generate_future_x_payload
from src.storage.db import init_db, save_article
from src.publisher.instagram import post_carousel

# Example configuration – in a real system these would be loaded from a config file
RSS_FEEDS = [
    "https://rss.cnn.com/rss/edition.rss",
    "https://feeds.bbci.co.uk/news/rss.xml",
]
NEWSAPI_QUERY = "latest"

def main() -> None:
    # 1. Gather raw articles from all sources
    articles = []
    for url in RSS_FEEDS:
        try:
            articles.extend(fetch_rss(url))
        except Exception as e:
            print(f"RSS fetch failed for {url}: {e}")
    try:
        articles.extend(fetch_newsapi(NEWSAPI_QUERY))
    except Exception as e:
        print(f"NewsAPI fetch failed: {e}")
    # Optional: add scraped URLs (placeholder list)
    # for extra_url in SCRAPE_URLS:
    #     articles.append(scrape_url(extra_url))

    # 2. Rank and select top 5
    ranked = rank_articles(articles)
    top_five = ranked[:5]

    # 3. Process each article
    conn = init_db()
    for article in top_five:
        # Generate all output variants
        factual_md = generate_factual_summary(article)
        editorial_md = generate_editorial_analysis(article)
        carousel = generate_carousel_slides(article)
        reel_script = generate_reel_script(article)
        future_payload = generate_future_x_payload(article)

        # Store a combined record (simplified)
        record = {
            "title": article.get("title"),
            "url": article.get("link"),
            "published": article.get("published"),
            "content": "\n\n---\n\n".join([factual_md, editorial_md, "Carousel data omitted", "Reel script omitted", "Future payload omitted"]),
        }
        save_article(conn, record)

        # Optional: post to Instagram if token is present
        token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
        if token:
            caption = factual_md.split("\n")[0]  # use headline as caption
            try:
                post_carousel(carousel, caption, token)
            except Exception as e:
                print(f"Instagram post failed: {e}")
        else:
            print("Instagram token not set – skipping posting.")

    conn.close()
    print(f"Run completed at {datetime.utcnow().isoformat()} UTC")

if __name__ == "__main__":
    main()
