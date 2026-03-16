# AGENT_CONTINUITY_SOLUTION.md

## Goal
Ensure all agents (Nova/Bob/Benedict/future agents) keep continuous execution, with measurable progress and automatic stall detection.

## Final Mechanism (all agents)

### 1) Unified Work Queue
- Source of truth: `PENDING_TASKS.md` (user-visible) + agent-local `SESSION_NOTES.md` (execution detail).
- Every active task must have:
  - owner agent
  - expected output artifact
  - next checkpoint time

### 2) Hourly Checkpoint Contract (mandatory)
Each active agent must append hourly checkpoint with:
- timestamp (UTC)
- task
- progress %
- evidence (file/link/log)
- blockers
- next-hour plan

Primary route: sessionKey messaging
Fallback: bridge files + `bridge/HOURLY_SYNC_LOG.md`

### 3) Continuity Watchdog
- Watchdog checks each agent heartbeat files/notes mtimes.
- Thresholds:
  - Warning: no meaningful movement > 90 min
  - Critical: no meaningful movement > 120 min
- Critical triggers:
  1) auto-ping to target agent bridge file
  2) escalate to HUBERT if still stale after one retry window

### 4) Shift & Handoff Rule
- Any agent ending a shift must leave handoff note with:
  - current state
  - unresolved blockers
  - first next action for successor

### 5) Daily Governance
- 21:00 SGT daily report to HUBERT first
- Archive only after HUBERT confirmation
- All agents maintain `daily-summaries/YYYY-MM-DD.md`

## Implementation Files
- `AGENT_COMMUNICATION_PROTOCOL.md`
- `bridge/HOURLY_REPORT_TEMPLATE.md`
- `bridge/HOURLY_SYNC_LOG.md`
- `tools/ops/check-agent-continuity.py`
- `REPORT_ARCHIVE_WORKFLOW.md`

## Success Criteria
1) No active task without hourly evidence
2) No silent stall > 2 hours
3) Every day has agent summaries + confirmed archive flow
