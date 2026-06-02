---
name: linkedin-monitor
description: Check LinkedIn connection-acceptance status for a list of target contacts and report which are accepted vs. still pending, with suggested next steps.
---

Check the LinkedIn connection-acceptance status for each contact in the target list below. For each profile, navigate to their LinkedIn page and determine whether the connection request has been accepted.

> Sanitized template. Replace the target list with your own contacts. Do not commit real prospect lists to a public repo — keep them in an ignored `targets.json`.

## Target list
Load contacts from `targets.json` (git-ignored), shaped like:
```json
[
  { "name": "First Last", "title": "CTO", "url": "https://www.linkedin.com/in/<slug>/" }
]
```

## How to read status
For each profile, detect:
- **Accepted** — a "1st" degree badge, or a "Message" button instead of "Connect/Pending".
- **Pending** — a "Pending" button.
- **Not connected** — a "Connect" button.

## Report
For each contact, output: name, title, status (Accepted / Pending / Not connected), and acceptance date if visible.

After all contacts, summarize which are still pending and suggest next steps:
- Accepted → send a brief follow-up DM (hand off to `outbound-agent` Day 18 step).
- Pending → wait; re-check on the next scheduled run.
- Not connected → re-send the connection request.
