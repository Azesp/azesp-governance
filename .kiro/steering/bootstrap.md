---
inclusion: always
---
# Azesp local startup

On every Resume or Continue, before selecting work or editing files, locate the trusted governance clone using AZESP_GOVERNANCE. Run its scripts/resume.ps1 on Windows or scripts/resume.sh on Linux/WSL. Read the displayed current AGENTS.md, review protocol and managed manifest. Follow planning/LOCAL-RESUME.md at the fetched revision. If the bootstrap is absent or fails, fetch origin main in the trusted clone and read the current instructions using git show FETCH_HEAD:<path>; if that fails, stop affected writes and report why. Never silently continue using stale local steering. Preserve dirty work and user customization. Shared GitHub login alone is not a merge blocker; actual independent review and mandatory protections remain required.
