# GTM Agent Skills

A library of autonomous **agent skills** for go-to-market workflows — outbound sequencing, LinkedIn monitoring, and campaign building. Each skill is a self-contained markdown spec (frontmatter + an ordered, deterministic workflow) that an AI agent runtime can execute on a schedule or on demand.

These are sanitized, reusable patterns extracted from production workflows. All real names, contacts, credentials, and client data have been replaced with placeholders.

## The pattern

Every skill is a single `SKILL.md` with:

- **Frontmatter** — `name` + `description` so the runtime knows when to trigger it.
- **An ordered workflow** — numbered steps the agent follows exactly, top to bottom.
- **Human-in-the-loop gates** — nothing irreversible (sending an email, messaging a prospect) happens without explicit approval.
- **Guardrails** — a "never violate" section that encodes the rules that matter.

This design treats the agent like a junior rep with a runbook: predictable, auditable, and safe to schedule unattended because the irreversible actions pause for a human.

## Skills

| Skill | What it does |
|---|---|
| [`outbound-agent`](outbound-agent.md) | Daily multi-touch outbound: CRM check → prospect research → role-specific drafting → approval → send/queue → reply handling → daily summary. Includes a JSON-based send queue for future-dated emails. |
| [`linkedin-monitor`](linkedin-monitor.md) | Checks connection-acceptance status for a target list and recommends next steps. |
| [`campaign-monitor`](campaign-monitor.md) | Polls an upstream research agent and builds one personalized cold-email campaign per lead once research is ready. |

## How they fit together

```
linkedin-monitor ──(accepted?)──► outbound-agent (Day 18 DM step)
research agent ───(results ready)──► campaign-monitor ──► sending platform
```

## Using these

1. Copy a skill folder.
2. Replace every `[BRACKETED]` placeholder and the messaging tables with your own.
3. Keep real data (contacts, emails, credentials) in git-ignored files (`targets.json`, `leads.json`, `.env`) — never in the `SKILL.md`.
4. Register the skill with your agent runtime / scheduler.

See [`sample-run.md`](sample-run.md) for an annotated walkthrough.

## Design notes

- **Approval gates over autonomy.** The expensive failure mode in outbound is sending the wrong thing to the right person. These skills always stop before an irreversible action.
- **Stateless-friendly.** The send queue lives as JSON files on disk, so a fresh agent run can pick up future-dated emails without external state.
- **One idea per message.** The drafting rules bias toward short, specific, researched emails over templated blasts.
