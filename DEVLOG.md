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
- **Troubleshooting (`Set-Content` & Git `pathspec`):** Hit an interactive PowerShell `Value:` prompt when running `Set-Content` without explicit flags, aborted with `Ctrl+C`, and later caught `fatal: pathspec 'requirements.txt' did not match any files` during `git add` because the aborted command never wrote the file to disk. Resolved by passing explicit `-Path` and `-Value` flags and verifying with `Get-Content` before staging.
- **Security Upgrade (`getpass`):** Replaced on-disk `.env` key storage with runtime in-memory `getpass` prompts using a Custom Torn API key scoped strictly to `user -> log`, keeping credentials off disk and keeping cloud AI isolated from local OS execution.
- **Constraint Check:** Hit AI free-tier daily usage limit after completing environment setup and `1_fetch_torn.py` scaffolding; paused cleanly at a documented checkpoint before live API testing.
## Day 2 — 2026-12-22 - API v2 Fetch, Local Summary Parser, and Reconciliation Holds
- Built `1_fetch_torn.py` (Torn API v2, `Authorization` header, pagination across 323 TCT log entries from 00:11:33 to 23:29:18, deduplication, `items.json` cache) and `2_generate_copy.py` (local-file summary + unmapped event report)[cite: 1].
- Verified money totals, nerve (272), job points (20), and work stats (+40 MAN, +66 INT, +45 END) against in-game data[cite: 1].
- Held/unresolved items: alcohol count mismatch (25 in script vs. 24 beers in pasted log), unverified Christmas totals, 9 generic `Crime success` entries counted for nerve only, 5 unmapped event types, no retry handling, and unconfirmed deletion of the old API key[cite: 1].
- Architecture drift noted: switched from runtime-only `getpass` memory entry to reading `TORN_API_KEY` from `.env` (`.env`, `.venv/`, `data.json`, `items.json`, and `data_2026-12-22.json` ignored)[cite: 1, 2].
- Env/editor fixes: process-scoped `RemoteSigned` execution policy, duplicate-line `IndentationError`, clipped `>>` paste, `Ctrl+S` before testing, and custom key rotation after API error 16[cite: 1].