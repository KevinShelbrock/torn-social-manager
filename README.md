# torn-social-manager

A local Windows 11 Python social media manager for Torn City updates—automating API data fetching, platform-specific post copy, and stat-card graphics with a local human-in-the-loop review queue.

## Architecture (4-Module Pipeline)
Instead of a single monolithic script, the application is decoupled into four standalone stages:
1. `1_fetch_torn.py` — Pulls Torn City API data and caches responses locally in `data.json` to stay well under Torn's 100 requests/minute rate limit.
2. `2_generate_copy.py` — Formats cached data into platform-specific social post drafts.
3. `3_create_visual.py` — Generates Torn-themed stat cards and graphics from cached metrics.
4. `4_scheduler.py` — Provides a local draft review queue before anything is published.

## Engineering Trade-Offs & Decisions
- **Native Python (`venv`) over Docker:** Runs directly on Windows 11 to avoid container resource overhead and keep local debugging fast while learning Python workflows.
- **Decoupled Modules:** Isolates bugs to a single stage so API changes or formatting tweaks do not break the entire pipeline.
- **Secret Hygiene & Least Privilege:** Uses a Limited Access Torn API key stored in a gitignored `.env` file (with `.env.example` committed as a safe configuration template).

## Setup
1. Clone the repository and create a virtual environment (`python -m venv venv`).
2. Copy `.env.example` to `.env` and add a **Limited Access** Torn API key.
3. Check `DEVLOG.md` for ongoing build notes, bug root causes, and milestone updates.
