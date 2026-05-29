---
title: InstaAgent – Project Requirements & Flow
---

# Overview
InstaAgent is an automated Python service that fetches current news, ranks the top stories, generates multiple Instagram‑ready content formats, stores the assets, and publishes them via the Instagram Graph API. The system is designed to run daily (or on demand) with zero‑cost hosting on free serverless platforms (Vercel or Netlify) and a local fallback.

# Functional Requirements
1. **News ingestion** – Pull articles from:
   - Configurable RSS feeds
   - NewsAPI.org (or similar) using a free API key
   - Optional web‑scraping for sites without RSS/API
2. **Story scoring** – Apply the multi‑factor ranking model defined in the specification (source authority, viral potential, cultural significance, etc.) and select the top **5** stories each run.
3. **Content generation** – For every selected story produce:
   - Factual news summary (markdown)
   - Editorial analysis (clearly labelled “Analysis”)
   - Instagram carousel (5‑slide dict structure)
   - Reel script (30‑60 s, hook‑summary‑CTA)
   - Future‑X payloads (JSON for other platforms)
4. **Storage** – Persist generated markdown/JSON in a lightweight SQLite DB (or JSON files) for audit and reuse.
5. **Posting** – Publish carousel and caption to Instagram using the **Instagram Graph API** with a long‑lived access token (username/password cannot be used).
6. **Scheduling** – Run automatically via:
   - Vercel/Netlify cron‑like triggers (free tier) **or**
   - Local `APScheduler` / system `cron` fallback.
7. **Testing** – Unit tests for each module with mocked external calls.

# Non‑Functional Requirements
- **Cost‑free**: Use free tiers of all services (NewsAPI free tier, Instagram Graph API, Vercel/Netlify free tier, SQLite storage).
- **Security**: Credentials stored only in environment variables or OS keyring; never hard‑coded.
- **Extensibility**: Modular layout makes it easy to add new news sources, output formats, or deployment targets.
- **Reliability**: Retries with exponential back‑off for network calls; graceful handling of missing images.

# High‑Level Flow
```
+-------------------+      +----------------------+      +-------------------+
|  News Sources     | -->  |  Fetch & Normalise   | -->  |  Scoring Engine   |
+-------------------+      +----------------------+      +-------------------+
                                 |                               |
                                 v                               v
                       +----------------------+      +-------------------+
                       | Content Generation   | -->  | Storage (SQLite)   |
                       +----------------------+      +-------------------+
                                 |                               |
                                 v                               v
                       +----------------------+      +-------------------+
                       | Scheduler / Trigger  | -->  | Instagram Poster  |
                       +----------------------+      +-------------------+
```

# Folder Structure (critical files highlighted)
```
InstaAgent/
├─ src/
│  ├─ __init__.py
│  ├─ fetcher/
│  │   ├─ __init__.py
│  │   ├─ rss.py          # RSS feed handling (feedparser)
│  │   ├─ api.py          # NewsAPI wrapper
│  │   └─ scraper.py      # HTML scraping (requests+BeautifulSoup)
│  ├─ scorer/
│  │   ├─ __init__.py
│  │   └─ ranking.py      # Weighted scoring implementation
│  ├─ generator/
│  │   ├─ __init__.py
│  │   ├─ factual.py      # Fact summary markdown
│  │   ├─ editorial.py    # Opinion piece (labelled)
│  │   ├─ carousel.py     # 5‑slide dict builder
│  │   ├─ reel.py         # 30‑60 s script builder
│  │   └─ future_x.py    # JSON payloads for X platforms
│  ├─ storage/
│  │   ├─ __init__.py
│  │   └─ db.py           # SQLite wrapper (SQLAlchemy optional)
│  ├─ publisher/
│  │   ├─ __init__.py
│  │   └─ instagram.py    # Graph API client, token handling
│  └─ main.py            # Orchestration entry point
├─ tests/
│   ├─ __init__.py
│   ├─ test_fetcher.py
│   ├─ test_scorer.py
│   ├─ test_generator.py
│   └─ test_publisher.py
├─ requirements.txt
├─ .env.example
└─ README.md
```

# Next Steps
- Populate the `.env` file later with `INSTAGRAM_ACCESS_TOKEN` and `NEWSAPI_KEY` (the user will provide them).
- Implement each placeholder module, starting with the fetcher and ranking logic, then generate content, and finally hook up Instagram posting.
- Write unit tests alongside implementation.
- Deploy to Vercel/Netlify and configure the daily trigger.

---

*This document is the single source of truth for project requirements and architectural flow.*