
Posterity Auditor Baseline & Historical Context


1. Candidate Positioning & Career Target

• Name: Kevin Shelbrock
• Target Roles: Technical Support Analyst, Technical Operations (TechOps), SaaS Support Engineer.
• Core Leverage: 10+ years of hands-on IT and SaaS technical support, escalation handling, and root-cause troubleshooting (including AppleCare Tier 2 and QuickBooks Online Guided Setup), now paired with Python automation, API integration, version control, and AI workflow orchestration.
• Narrative Arc: Not a junior developer guessing at syntax—an experienced support and operations troubleshooter learning Python and Git workflows from scratch while applying production habits (isolation, least privilege, reproducibility, and root-cause documentation) from day one.

2. Project Scope & Long-Term Roadmap (torn-social-manager)

• Objective: Automate data collection, copy drafting, and stat-card visual generation for Torn City social updates while maintaining human-in-the-loop review before posting.
• Phased Content Roadmap:
	• Phase 1: Daily player ledger updates (activity log, profile snapshot, battle stats, net worth/working stats).
	• Phase 2: Special event updates (e.g., Christmas Town loot and progress tracking).
	• Phase 3: Crime-specific updates (including faction Organized Crimes).
	• Phase 4: General faction activity updates.
	• Phase 5: "Big News" updates (major Torn Times articles and high-engagement forum developments).

3. Completed Milestones (Audit Trail)


Class Day 1 (2026-12-21) — Posterity Auditor Workflow & GitHub Portfolio Infrastructure

• What Was Built:
	• Designed a role-separated two-AI workflow: one AI acts strictly as a Python Dev Tutor; the second acts as the Posterity Auditor to prevent black-box coding and enforce public documentation.
	• Installed Git on Windows 11 via winget, resolved PowerShell PATH refresh behavior, configured global Git author identity (user.name and user.email), and fixed a lowercase clone URL redirect (git remote set-url origin).
	• Created public repository KevinShelbrock/torn-social-manager with README.md, DEVLOG.md, .env.example, and a Python .gitignore blocking .env, .venv/, and data.json.
	• Updated GitHub profile bio to reflect 10+ years of IT/SaaS support experience building Python automation and API tooling.
• Recruiter Value: Established documentation, version control, and secret hygiene before writing line one of application code.

Class Day 2 (2026-12-21 Evening) — Environment Isolation, Dependency Pinning & Zero-Storage Key Design

• What Was Built:
	• Audited system Python installations (py -0p), identifying Python 3.15 (default) alongside 3.11.
	• Created an isolated project virtual environment (.venv) pinned explicitly to Python 3.15 (py -3.15 -m venv .venv) and verified isolation via .\.venv\Scripts\python.exe.
	• Installed requests==2.34.2 inside .venv (alongside transitive dependencies certifi, charset-normalizer, idna, urllib3) and pinned requirements.txt.
	• Troubleshooting Logged: Hit an interactive PowerShell Value: prompt when running Set-Content without explicit flags, aborted with Ctrl+C, and caught fatal: pathspec 'requirements.txt' did not match any files on git add. Resolved using explicit -Path and -Value flags and verified with Get-Content.
	• Security Upgrade: Replaced on-disk .env API key storage with runtime in-memory getpass prompts using a Custom Torn API key scoped strictly to user -> log, keeping credentials off disk and keeping cloud AI isolated from direct OS command execution.
	• Quiz Result: Scored 4/4 (100%) on environment isolation, dependency pinning rebuild behavior, PowerShell parameter prompting, and zero-storage API architecture.
• Recruiter Value: Prevented "it works on my machine" drift via .venv and requirements.txt, demonstrated threat modeling by isolating cloud AI from local OS execution, and logged real CLI root-cause fixes in DEVLOG.md.

4. Current State & Next Entry Point (Class Day 3)

• Repository Status: .gitignore, .env.example, README.md, DEVLOG.md, and requirements.txt are committed and pushed to main.
• Next Technical Step: Complete the default_day() TODO in 1_fetch_torn.py (defaulting to yesterday in TCT), run the first live API fetch into data.json using .\.venv\Scripts\python.exe 1_fetch_torn.py, and verify entry counts and timestamps against Torn's in-game log.