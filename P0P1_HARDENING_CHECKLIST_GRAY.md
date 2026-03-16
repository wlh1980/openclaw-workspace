# P0/P1 Hardening Checklist (Gray Run)

## Gray Window
- Start: 2026-03-15 09:03 UTC
- End (evaluation): 2026-03-17 09:03 UTC
- Policy: Gray only for 2 days, then decide formal release.

## Checklist

### P0 (Immediate)
1) Telegram group no-reply troubleshooting checklist
- Owner: Bob DevOps
- Acceptance: test in target group with expected trigger behavior

2) openclaw.json group config hardening
- Owner: Bob DevOps + Bob Architect
- Acceptance: no allowlist silent-drop risk for intended groups

3) bindings top-level route audit
- Owner: Bob Architect
- Acceptance: route validation passes; no misplaced bindings

4) config safety gate enforcement
- Owner: Nova + Bob DevOps
- Acceptance: backup + gray + rollback evidence for risky changes

### P1 (This week)
5) shared/ resource mechanism across agents
- Owner: Bob DevOps
- Acceptance: shared folder linked and documented

6) reasoning/streamMode standardization
- Owner: Nova + Bob Architect
- Acceptance: consistent output behavior and no reasoning leakage

## Release Rule
- Do NOT formalize during gray window.
- After 2-day observations, produce evaluation report and then formalize.
