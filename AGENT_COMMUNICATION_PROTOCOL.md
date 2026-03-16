# AGENT_COMMUNICATION_PROTOCOL.md

## Scope
Applies to Nova, Bob, Benedict, and any future agents.

## Goals
1. No context fragmentation
2. No lost handoff
3. No single-point routing failure

## Routing Priority
1. **Primary:** `sessions_list` -> `sessions_send(sessionKey=...)`
2. **Fallback:** File bridge handoff under `/root/.openclaw/workspace/bridge/`

## Mandatory Rules
- Never rely on ad-hoc labels (e.g., `label:nora`) as sole route.
- Before sending, refresh target session via `sessions_list`.
- If session route fails, write handoff file immediately (do not block work).
- Every meaningful milestone must be synchronized to Nova.

## Handoff Packet (required fields)
- timestamp (UTC)
- from_agent / to_agent
- task
- decision
- changed_files
- artifacts
- risks_or_blockers
- next_owner

## File Bridge Endpoints
- Bob -> Nova: `/root/.openclaw/workspace/bridge/bob_to_nova.md`
- Benedict -> Nova: `/root/.openclaw/workspace/bridge/benedict_to_nova.md`
- Nova -> Bob: `/root/.openclaw/workspace/bridge/nova_to_bob.md`
- Nova -> Benedict: `/root/.openclaw/workspace/bridge/nova_to_benedict.md`

## New Agent Onboarding Checklist
1. Add agent endpoint to `AGENT_REGISTRY.md`
2. Create bridge files `<agent>_to_nova.md` and `nova_to_<agent>.md`
3. Add protocol summary to that agent's `SESSION_NOTES.md`
4. Verify one test handoff both directions
5. Log completion in daily memory

## User Reply Requirements (mandatory)
- Agents must proactively update HUBERT on key milestones; do not wait to be chased.
- Before risky changes: announce plan + risk briefly.
- During gray/canary windows: send periodic checkpoints.
- On any anomaly: alert immediately with rollback status.
- After stabilization: send closure summary.

## Hourly Cross-Agent Reporting Mechanism (mandatory)
- During active execution windows, each active agent must file an hourly report.
- Cadence: once per hour (UTC), with timestamp.
- Required report fields:
  - current task
  - progress %
  - newly learned/produced outcomes
  - blockers/risks
  - next-hour plan
- Routing:
  1) Primary: sessionKey route (`sessions_send`)
  2) Fallback: append to `/root/.openclaw/workspace/bridge/HOURLY_SYNC_LOG.md` and the agent bridge file.
- Shift handoff rule: if one agent stops work, it must leave a handoff entry in the same hourly format before stopping.

## Change-Safety Coupling
Any config/memory architecture change must follow:
backup -> gray/canary -> soak -> formalize.
Communication protocol updates follow the same rollout discipline.

## Daily Summary Archival (mandatory)
- Every active agent must produce one daily work summary (UTC day) and archive it in its own workspace.
- Required path pattern: `daily-summaries/YYYY-MM-DD.md`.
- Must include: completed work, in-progress, blockers/risks, next actions.
- Maintain `daily-summaries/INDEX.md` for quick retrieval.


## Daily Information Aggregation (mandatory)
- Every active agent must submit same-day progress to Nova before daily cutoff.
- Cutoff: 20:30 SGT (UTC+8) each day.
- Required fields:
  - completed
  - in_progress
  - blockers_or_risks
  - next_actions
- Nova is the single aggregation owner and must consolidate all agent updates into one report.
- Only consolidated team report is sent to HUBERT at 21:00 SGT.
- Individual agent emails to HUBERT are disabled unless explicitly requested.
