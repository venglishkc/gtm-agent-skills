---
name: linkedin-monitor
description: Inspect and report LinkedIn connection state when the user asks which target contacts are accepted, pending, not connected, unavailable, or ready for a proposed follow-up. Keep monitoring read-only and require exact approval for connection requests or messages.
---

# LinkedIn Monitor

Produce an evidence-backed status report without changing LinkedIn state.

## Required inputs

Load a user-provided target list containing a stable contact ID, name, title, and LinkedIn URL. Do not commit the live list. Confirm which signed-in LinkedIn account is in scope before inspection.

## Workflow

1. Validate each URL and deduplicate contacts by stable ID and canonical profile URL.
2. Open each profile read-only and record the observation time.
3. Classify only from visible evidence:
   - `accepted`: first-degree indicator or an available direct message action.
   - `pending`: visible pending invitation state.
   - `not_connected`: visible connect action with no pending state.
   - `unavailable`: inaccessible profile, challenge, rate limit, or ambiguous UI.
4. Do not infer an acceptance date unless LinkedIn visibly supplies it.
5. Report status, evidence text, observation time, and suggested next action per contact.
6. Treat every suggested connection request or DM as a proposal. Show the exact profile, account, and message if any, then pause for explicit approval.
7. If an action is approved, recheck the profile state, execute once, and capture visible destination confirmation. Otherwise remain read-only.

## Failure handling

- Mark challenge pages, blocked profiles, and ambiguous controls `unavailable`; do not substitute a search snippet.
- Stop the run if LinkedIn indicates automation limits or account restriction.
- Do not retry an unchanged failed action.

## Output

Return a table with `contact_id`, name, title, status, observed evidence, observed time, and proposed next action. Separately list any approved actions and their receipts.

## Never violate

- Monitoring is read-only by default.
- Never send a connection request or DM without exact approval.
- Never claim a status from stale cached data or an unverified search result.
