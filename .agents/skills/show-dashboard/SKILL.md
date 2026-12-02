---
name: show-dashboard
description: Open the current project's local dashboard in a Codex panel from a chat window.
---

# Show Dashboard

Use this when the user asks to open, show, or view the dashboard for the project in the current chat.

## Procedure

1. Resolve the current workspace root and check that it contains `dashboard.py`. If it does not, locate the dashboard for the current project using the workspace context; do not open a dashboard belonging to a different project.
2. Start the local dashboard server from that root with `python -B dashboard.py` (or the platform's Python launcher if `python` is unavailable). Keep the process running; the server prints a localhost URL and serves only the rendered dashboard on loopback.
3. Read the printed URL and use the Codex `open_in_codex` tool with target `{ type: "browser", url: "<printed localhost URL>" }` to show it in the current chat's panel. Do not construct or guess the port or URL. If the server fails to start or no URL is printed, report the error and stop.
4. Tell the user the dashboard is open and that the server process must remain running while they view it. Stop the server only if the user asks or when its owning session is being closed.

Do not expose the dashboard beyond localhost, publish it, or send its project data elsewhere. Opening the panel is the requested outcome; do not modify project records as part of this skill.
