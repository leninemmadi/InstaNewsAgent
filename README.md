# InstaAgent

Automated news‑to‑Instagram pipeline.

## Quick start
1. **Clone / create the repo** (already present).
2. **Create a virtual environment** and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Add credentials** – copy `.env.example` to `.env` and fill in:
   - `INSTAGRAM_ACCESS_TOKEN` – long‑lived Instagram Graph API token (see documentation).
   - `NEWSAPI_KEY` – free API key from https://newsapi.org/.
4. **Run the pipeline locally**:
   ```bash
   python -m src.main
   ```
   This will fetch, rank, generate content, store it in SQLite, and (if a token is present) publish to Instagram.

## Deployment
- **Vercel**: add the project, set environment variables (`INSTAGRAM_ACCESS_TOKEN`, `NEWSAPI_KEY`), and create a `vercel.json` with a daily cron schedule.
- **Netlify**: similar – add site, configure **Build & Deploy > Environment**, and create a `netlify.toml` with `[[functions.cron]]`.

## Project documentation
See **PROJECT_DOC.md** for full requirements, architecture diagram, and folder layout.

---

*The implementation skeleton is in `src/`. Add actual logic to each module as you progress.*