"""Scoring / ranking engine.

Implements ``score_story(article)`` which returns a numeric score based on the weighted model
outlined in the specification (source authority, viral potential, cultural significance, etc.).
Also provides ``rank_articles(articles)`` which sorts a list of article dicts descending by score.
"""

from typing import List, Dict

# Weight constants (as percentages of total 100)
WEIGHTS = {
    "source_authority": 20,
    "viral_potential": 15,
    "cultural_significance": 15,
    "national_impact": 15,
    "public_interest": 15,
    "instagram_shareability": 10,
    "save_potential": 5,
    "discussion_potential": 5,
}


def _dummy_metric(value: str) -> float:
    """Placeholder for a real metric calculation.

    In a full implementation you would map ``value`` to a numeric confidence
    (e.g., source reputation, social media shares, etc.). For now we return
    ``1.0`` for every metric so that all articles get the same base score.
    """
    return 1.0


def score_story(article: Dict[str, str]) -> float:
    """Calculate a weighted score for a single article.

    The function extracts simple placeholders from the article dict; a production
    version would integrate real signals (API metrics, sentiment, reach, etc.).
    """
    # In a real system you would derive these from the article metadata.
    source_authority = _dummy_metric(article.get("source", ""))
    viral_potential = _dummy_metric(article.get("social_shares", ""))
    cultural_significance = _dummy_metric(article.get("cultural_tags", ""))
    national_impact = _dummy_metric(article.get("national_tags", ""))
    public_interest = _dummy_metric(article.get("public_interest", ""))
    instagram_shareability = _dummy_metric(article.get("instagram_potential", ""))
    save_potential = _dummy_metric(article.get("save_potential", ""))
    discussion_potential = _dummy_metric(article.get("discussion_potential", ""))

    total = (
        source_authority * WEIGHTS["source_authority"] +
        viral_potential * WEIGHTS["viral_potential"] +
        cultural_significance * WEIGHTS["cultural_significance"] +
        national_impact * WEIGHTS["national_impact"] +
        public_interest * WEIGHTS["public_interest"] +
        instagram_shareability * WEIGHTS["instagram_shareability"] +
        save_potential * WEIGHTS["save_potential"] +
        discussion_potential * WEIGHTS["discussion_potential"]
    )
    # Normalize to a 0‑100 scale
    return total / 100.0


def rank_articles(articles: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """Return the list of articles sorted by descending score.
    """
    scored = [(article, score_story(article)) for article in articles]
    scored.sort(key=lambda pair: pair[1], reverse=True)
    return [pair[0] for pair in scored]
