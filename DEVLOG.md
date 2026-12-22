markdown
# Development Log — torn-social-manager

## 2026-12-21 — Project Initialization & Architecture Baseline
- **Goal:** Build a local Windows 11 Python social media manager for Torn City updates while documenting real troubleshooting and architectural trade-offs.
- **Architecture Decision:** Split the app into 4 decoupled scripts (`1_fetch_torn.py`, `2_generate_copy.py`, `3_create_visual.py`, `4_scheduler.py`) instead of a single monolith or Docker container.
- **Why:** Keeps local execution fast on Windows 11 without container overhead, isolates failures to one module at a time, and caches API responses in `data.json` to respect Torn's 100 requests/minute rate limit.
- **Secret Hygiene:** Configured `.gitignore` to block `.env` and `data.json`, and added `.env.