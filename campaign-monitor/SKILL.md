---
name: campaign-monitor
description: Turn completed lead research into reviewable cold-email campaign drafts when the user asks to monitor a research batch, validate lead readiness, prepare personalized sequences, or reconcile campaign creation. Never create, activate, or enroll recipients without exact approval.
---

# Campaign Monitor

Validate an upstream research packet and prepare one campaign draft per eligible lead.

## Required inputs

- A dated research packet with a stable lead ID, organization, verified website, source-backed issue, outreach angle, and source locators
- A separately supplied verified email record and suppression state
- Campaign naming convention, offer, cadence, sender identity, and exclusions
- Destination account and authenticated tool only if the user requests a write

## Workflow

1. Read the upstream packet once. If it is incomplete or still changing, report `WAITING` and stop without external mutations.
2. Validate every lead. Mark `HOLD` when the email is missing or unverified, the lead is suppressed, research lacks a source, or the packet is stale for the user's decision window.
3. For each eligible lead, draft a four-touch sequence using only the verified issue and approved offer:
   - Day 1: specific observation, relevance, soft question.
   - Day 3: distinct value or evidence angle.
   - Day 7: short timing check.
   - Day 14: respectful close-the-loop.
4. Do not invent pricing, customer outcomes, urgency, or personal facts. Keep each touch independently understandable.
5. Present a campaign manifest containing destination account, campaign name, lead ID, recipient, sequence, schedule, sources, and suppression result.
6. Pause for exact approval of campaign creation. Creation approval does not include activation or recipient enrollment unless those actions are explicitly named.
7. Immediately before any approved write, recheck email, suppression, destination account, campaign name collisions, and current research version.
8. Create only the approved draft campaign. Capture its destination ID and visible state. Leave it inactive unless activation was separately approved.
9. Report skipped leads and failed writes. A write without a verified destination ID is `UNPROVEN` and must not be retried unchanged.

## Output

Return `READY`, `WAITING`, `HOLD`, `CREATED_INACTIVE`, or `UNPROVEN` per lead, plus the campaign manifest, evidence gaps, external receipts, and next approval needed.

## Never violate

- Never create, activate, enroll, or send without exact action-level approval.
- Never merge emails from an unverified source.
- Never turn incomplete research into send-ready copy.
- Never treat an upstream agent's completion claim as source evidence by itself.
