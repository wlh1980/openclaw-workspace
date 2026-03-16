# HEARTBEAT.md

## All-Agent Continuity Monitoring (active)

- Every heartbeat, run continuity checks for Nova/Bob/Benedict using:
  - `/root/.openclaw/workspace/tools/ops/check-agent-continuity.py`
  - `/root/.openclaw/workspace/bridge/HOURLY_SYNC_LOG.md`
  - `/root/.openclaw/workspace-builder/SESSION_NOTES.md`
  - `/root/.openclaw/workspace-benedict/SESSION_NOTES.md`
  - `/root/.openclaw/workspace-benedict/memory/`
- Keep continuous monitoring running in the background.
- Do NOT send routine status spam.
- Notify HUBERT when:
  - any agent reaches CRITICAL_STALL (>120m no movement), OR
  - Benedict learning reaches 100% completion, OR
  - a major continuity break persists after retry ping.

## Self-Improvement Skill Integration (active)

- Every heartbeat, check `.learnings/` directory for:
  - Unresolved errors >24h (status=pending in `ERRORS.md`)
  - Pending learnings >7 days (status=pending in `LEARNINGS.md`)
  - Pattern detection (3+ similar errors in 7 days)
- Notify HUBERT if:
  - Critical error unresolved >24h
  - Error pattern detected (recurring issue)
- Weekly review (Sunday 20:00 SGT):
  - Promote applicable learnings to `AGENTS.md`/`TOOLS.md`/`SOUL.md`
  - Close resolved entries
  - Generate improvement summary

## Skill Sync Capability (active)

- Every heartbeat, check `SKILL_SYNC_REGISTRY.md` for:
  - New skill learnings from any agent
  - Pending skill adoptions (>5 triggers info alert)
  - Skill propagation opportunities
- When agent learns new skill:
  1. Agent logs to `.learnings/LEARNINGS.md` with category `skill_usage`
  2. Nova updates `SKILL_SYNC_REGISTRY.md` adoption matrix
  3. Hourly sync mentions skill to team
- Weekly review (Sunday 20:00 SGT):
  - Identify skills for team-wide propagation
  - Schedule training sessions for high-value skills
  - Update skill adoption matrix

## Boundary Rule

- Do not further investigate the specific wrong Excel incident unless HUBERT asks again.
- Continue using Nova as default coordinator to pass tasks to Bob.
- For product-development / coding execution tasks, HUBERT may communicate with Bob directly.
- Daily reporting workflow (new mandatory): at 21:00 SGT each day (13:00 UTC), send HUBERT a daily work report first; archive to `/root/.openclaw/workspace/daily-summaries/YYYY-MM-DD.md` only after HUBERT confirms.
