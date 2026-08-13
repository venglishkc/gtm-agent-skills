# GTM Agent Skills

Three installable Codex skills that turn common go-to-market work into reviewable decisions: prospect research and drafting, LinkedIn connection monitoring, and campaign preparation.

![Offline validation report](docs/validation-report.png)

## Business problem

Growth teams repeat the same high-risk work across CRM, research, inbox, LinkedIn, and sending tools. The hard part is not generating text; it is preserving source truth, contact status, opt-outs, approvals, and an audit trail while moving work forward. These skills separate read-only preparation from external writes and require exact approval at every irreversible boundary.

## Architecture and data flow

```text
CRM / target files / research packet
               |
               v
       read-only normalization
               |
               v
      draft or recommendation
               |
               v
       exact approval checkpoint
          |             |
       no approval     approved
          |             |
        HOLD            v
                external action + receipt
                          |
                          v
                    state update
```

## Skills

| Folder | Decision workflow |
|---|---|
| [`outbound-agent/`](outbound-agent/) | Prioritize due work, research, draft, approve, send or queue, and reconcile CRM state. |
| [`linkedin-monitor/`](linkedin-monitor/) | Inspect connection state, report evidence, and propose—but never auto-execute—the next action. |
| [`campaign-monitor/`](campaign-monitor/) | Validate a research packet, draft one campaign per eligible lead, then pause before creating or activating anything. |

Each folder contains a real `SKILL.md` plus `agents/openai.yaml` discovery metadata. Copy one folder into a Codex skills directory or invoke the validation tools against this repository.

## Setup and validation

No runtime dependency is required for the skills themselves. Python 3.10+ runs the repository tests:

```bash
python -m unittest discover -s tests -v
python scripts/validate_skills.py
```

Before using a skill, provide only the source files it names and configure the relevant authenticated connector or browser. Keep live contacts, credentials, and approval receipts out of the public repository.

## Failure handling

- Missing or malformed source records become `HOLD`; they are never guessed.
- Unverified email addresses are excluded from send-ready work.
- A contact opt-out suppresses every queued or proposed follow-up.
- A stale or ambiguous approval cannot authorize a send, connection request, campaign creation, or activation.
- Failed external writes remain pending until the destination produces a receipt.
- Read-only monitoring never mutates CRM, LinkedIn, or a campaign platform.

## Verified case study

The included fictional fixtures and tests prove that all three skill packages have valid frontmatter, matching discovery metadata, explicit approval boundaries, and no unresolved bracketed placeholders. They do not claim live replies, meetings, revenue, or deliverability outcomes.

## Repository map

- `examples/` — fictional source packets used for dry runs.
- `scripts/validate_skills.py` — deterministic package and guardrail validation.
- `tests/test_skills.py` — regression tests for structure and approval language.
- `docs/validation-report.svg` — visual proof of the offline validation scope.
