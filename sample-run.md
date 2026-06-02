# Sample run — `outbound-agent`

An annotated walkthrough of one daily execution against fictional data.

---

**Agent:** Starting daily outbound run.

**Step 1 — CRM check.** 3 prospects due today:
```
1. Acme Health — J. Rivera (CFO)        — Email 2 due (Day 7)
2. Beacon Systems — T. Okafor (CEO)     — Email 1 due (Day 1, new)
3. Cedar Group — M. Lindqvist (VP Ops)  — reply received, needs response
```
> Action list confirmed by human.

**Step 2 — Research.** For Beacon Systems (new): found a leadership change 3 weeks ago and a public initiative that maps to the offer. Angle = CEO strategic/timing.

**Step 3 — Draft (Beacon, full sequence).**
```
TO: T. Okafor, CEO at Beacon Systems
SEQUENCE: Email 1 (Day 1)
ANGLE: new-leadership timing window
---
Subject: beacon's q3 ops initiative
[4-sentence body opening on the specific initiative, one value line, low-friction CTA]
---
Approve all? (approve all / edit specific / skip)
```
> Human: "approve all."

**Step 4 — Send/queue.** Email 1 sent now. Emails 2–4 written to `outreach-queue/` with send dates Day 7 / 14 / 21.

**Step 8 — Reply (Cedar Group).** M. Lindqvist replied "interested, but send details first." Draft offers the one-page brief and proposes a 20-minute call.
> Human: "send."

**Step 9 — Daily summary.**
```
OUTREACH — DAILY SUMMARY (2026-01-15)
Emails sent: 2   Queued: 3   LinkedIn: 0   Replies handled: 1   Skipped: 0
CRM updates: 3   Hot leads: Cedar Group   Due tomorrow: none
```

---

Note how every send paused for a one-word human approval, and how the future-dated emails persist as files so tomorrow's run (a fresh agent with no memory) still fires them on schedule.
