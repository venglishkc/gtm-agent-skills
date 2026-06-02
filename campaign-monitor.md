---
name: campaign-monitor
description: Poll an upstream research agent for completed lead research, then build one personalized cold-email campaign per lead in the sending platform once results are ready.
---

## Objective
Check an upstream research agent for completed research on a batch of leads. If the research is ready (site analysis + outreach angle per lead), build one cold-email campaign per lead in the sending platform. If it is not ready, do nothing and let the scheduled run try again later.

> Sanitized template. Replace `[RESEARCH_AGENT_URL]`, `[CAMPAIGN_PLATFORM_URL]`, and the lead list. Keep real lead emails in a git-ignored `leads.json`, never in this file.

## Step 1 — Connect to the browser
Connect to the working browser profile and get (or create) a tab group.

## Step 2 — Open the research agent
Navigate to `[RESEARCH_AGENT_URL]`.

## Step 3 — Check for a response
Read the latest messages from the agent:
```js
const msgs = Array.from(document.querySelectorAll('article'));
JSON.stringify(msgs.slice(-5).map(m => m.innerText?.slice(0, 600)));
```
- If the agent has **not** responded yet (last message is still yours): stop. The task re-runs automatically.
- If the agent is **still working**: stop and wait.

## Step 4 — Extract the research
When the response is ready, extract each lead's: Name, URL, Email, Site Issues, Outreach Angle. Merge with any known emails from `leads.json`. Skip leads with no email and note them.

## Step 5 — Build campaigns
Navigate to `[CAMPAIGN_PLATFORM_URL]`. For each lead with an email, create a campaign named `[PREFIX] — [Lead Name]` with a 4-email sequence built from that lead's specific findings:
- **Email 1 (Day 1):** Cold intro opening on a specific observation about their site; one-line value prop; soft question CTA.
- **Email 2 (Day 3):** Value add / social proof; offer a quick look.
- **Email 3 (Day 7):** Short follow-up on the pain point; check timing.
- **Email 4 (Day 14):** Friendly break-up.

Rules: no pricing in cold emails, no em dashes, peer-to-peer tone (not corporate).

## Step 6 — Report
List campaigns created (name + recipient), leads skipped (no email), and any errors.

## Success criteria
- Each lead with a known email has its own campaign with a 4-email sequence personalized to that lead's site issues.
- Campaigns follow the `[PREFIX] — [Lead Name]` naming convention.
