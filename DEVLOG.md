markdown
# Development Log — torn-social-manager

## 2026-12-21 — Project Initialization & Architecture Baseline
- **Goal:** Build a local Windows 11 Python social media manager for Torn City updates while documenting real troubleshooting and architectural trade-offs.
- **Architecture Decision:** Split the app into 4 decoupled scripts (`1_fetch_torn.py`, `2_generate_copy.py`, `3_create_visual.py`, `4_scheduler.py`) instead of a single monolith or Docker container.
- **Why:** Keeps local execution fast on Windows 11 without container overhead, isolates failures to one module at a time, and caches API responses in `data.json` to respect Torn's 100 requests/minute rate limit.
- **Secret Hygiene:** Configured `.gitignore` to block `.env` and `data.json`, and added `.env.
## 2026-12-21 (Evening) — Environment Isolation, Dependency Pinning & Zero-Storage Key Design
- **Python & `.venv` Baseline:** Audited local installs (`py -0p` showing Python 3.15 default + 3.11) and initialized an isolated `.venv` pinned to Python 3.15.
- **Dependencies:** Installed `requests==2.34.2` inside `.venv` (alongside transitive dependencies `certifi`, `charset-normalizer`, `idna`, `urllib3`) and pinned `requirements.txt` for reproducible rebuilds.
- **Security Upgrade (`getpass`):** Replaced on-disk `.env` key storage with runtime in-memory `getpass` prompts using a Custom Torn API key scoped strictly to `user -> log`, keeping credentials off disk and keeping cloud AI isolated from local OS execution.
- **Constraint Check:** Hit AI free-tier daily usage limit after completing environment setup and `1_fetch_torn.py` scaffolding; paused cleanly at a documented checkpoint before live API testing.
Use code with caution.
