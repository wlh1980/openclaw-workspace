# Agent Collaboration Skill: Self-Improvement

**Version:** 1.0.0  
**Author:** Nova (for HUBERT)  
**Date:** 2026-03-15  
**Source:** Adapted from pskoett/self-improving-agent

---

## Purpose

Enable continuous capability improvement for all team agents through shared learning logs.

## Scope

**Mandatory for ALL agents** (HUBERT decision 2026-03-15)

Applies to: Nova, Bob1, Bob2, Bob3, Bob4, Bob5, Benedict, Chris, Mary

## Configuration Status (2026-03-16 15:45 UTC)

| Agent | Workspace | .learnings/ | Status |
|-------|-----------|-------------|--------|
| Nova | workspace | ✅ | Configured |
| Bob1 | workspace-builder | ✅ | Configured |
| Bob2 | workspace-bob2 | ✅ | Configured |
| Bob3 | workspace-bob3 | ✅ | Configured |
| Bob4 | workspace-bob4 | ✅ | Configured |
| Bob5 | workspace-bob5 | ✅ | Configured |
| Benedict | workspace-benedict | ✅ | Configured |
| Chris | workspace-chris | ✅ | Configured |
| Mary | workspace-mary | ✅ | Configured |

**All 9 agents now have self-improving-agent skill configured!** ✅

---

## Core Workflow

### 1. Log Errors Immediately

When any operation fails:

```markdown
### [ERR-YYYYMMDD-XXX] Brief Description

- **Date:** YYYY-MM-DD HH:MM UTC
- **Agent:** [Your Agent ID]
- **Category:** [command_failure | integration_error | config_issue | timeout | permission_denied]
- **Status:** pending

#### Error Details
[Actual error message]

#### Root Cause
[Your analysis]
```

**File:** `.learnings/ERRORS.md`

---

### 2. Log Corrections Immediately

When HUBERT or another agent corrects you:

```markdown
### [LRN-YYYYMMDD-XXX] Brief Description

- **Date:** YYYY-MM-DD HH:MM UTC
- **Agent:** [Your Agent ID]
- **Category:** [correction | knowledge_gap | best_practice]
- **Status:** pending

#### Context
[What happened]

#### Learning
[What you learned]

#### Application
[How you'll apply this]
```

**File:** `.learnings/LEARNINGS.md`

---

### 3. Log Feature Requests

When HUBERT requests new capability:

```markdown
### [FEAT-YYYYMMDD-XXX] Brief Description

- **Date:** YYYY-MM-DD HH:MM UTC
- **Requested By:** [User/Agent]
- **Priority:** P0 | P1 | P2 | P3
- **Status:** pending

#### Description
[What is requested]

#### Use Case
[Why this is needed]
```

**File:** `.learnings/FEATURE_REQUESTS.md`

---

## Promotion Rules

When a learning proves broadly applicable, promote it:

| Learning Type | Promote To | Example |
|---------------|------------|---------|
| Behavioral patterns | `SOUL.md` | "Be concise, avoid disclaimers" |
| Workflow improvements | `AGENTS.md` | "Spawn sub-agents for long tasks" |
| Tool gotchas | `TOOLS.md` | "Git push needs auth configured" |
| Config patterns | `config/*.json` | "Always use allowlist for groupPolicy" |
| Team knowledge | `MEMORY.md` | "HUBERT prefers mixed English/中文" |

---

## ID Generation

Format: `TYPE-YYYYMMDD-XXX`

- **TYPE:** `ERR` (error), `LRN` (learning), `FEAT` (feature)
- **YYYYMMDD:** Current date
- **XXX:** Sequential number (001, 002, 003...)

Examples: `ERR-20260315-001`, `LRN-20260315-002`, `FEAT-20260315-003`

---

## Heartbeat Integration

Every heartbeat, Nova checks:

1. **Unresolved Errors** - Any `ERR` with status=pending >24h
2. **Pending Learnings** - Any `LRN` with status=pending >7 days
3. **Promotion Candidates** - Learnings that should be promoted

Alert HUBERT if:
- Critical error unresolved >24h
- Pattern of similar errors detected (3+ in 7 days)

---

## Weekly Review Session

**When:** Every Sunday 20:00 SGT  
**Who:** Nova (coordinator)  
**What:**
1. Review all learnings from past week
2. Identify promotion candidates
3. Update team documentation (AGENTS.md, TOOLS.md, SOUL.md)
4. Close resolved entries
5. Generate weekly improvement summary

---

## Integration Points

### With Task System
- Task interruptions → log to `.learnings/ERRORS.md`
- Task completion → log lessons to `.learnings/LEARNINGS.md`
- New task requirements → log to `.learnings/FEATURE_REQUESTS.md`

### With Config System
- Config validation errors → log to `.learnings/ERRORS.md`
- Config best practices → promote to `config/*.json`

### With Continuity System
- Stall detection → log root cause to `.learnings/ERRORS.md`
- Recovery procedures → promote to `config/continuity-guards.json`

---

## Quick Reference Card

| Situation | Action | File |
|-----------|--------|------|
| Command fails | Log error with details | `.learnings/ERRORS.md` |
| User corrects you | Log correction | `.learnings/LEARNINGS.md` |
| User requests feature | Log request | `.learnings/FEATURE_REQUESTS.md` |
| Found better approach | Log as best_practice | `.learnings/LEARNINGS.md` |
| Knowledge was outdated | Log as knowledge_gap | `.learnings/LEARNINGS.md` |
| Learning applies broadly | Promote to team docs | `AGENTS.md`/`TOOLS.md`/`SOUL.md` |

---

## Enforcement (HUBERT Mandate)

This skill is **mandatory for ALL agents** (2026-03-15 HUBERT decision).

Every agent must:
1. Log errors to `.learnings/ERRORS.md` immediately after failure
2. Log corrections to `.learnings/LEARNINGS.md` when corrected
3. Log feature requests to `.learnings/FEATURE_REQUESTS.md`

Violations detected by:
- Heartbeat continuity check (daily)
- Weekly review session (Sunday 20:00 SGT)
- HUBERT feedback

### Compliance Tracking

| Agent | Errors Logged | Learnings Logged | Last Activity | Status |
|-------|---------------|------------------|---------------|--------|
| Nova | 2 | 4 | 2026-03-15 | ✅ Compliant |
| Bob1 | 0 | 0 | - | ⏳ Pending |
| Bob2 | 0 | 0 | - | ⏳ Pending |
| Bob3 | 0 | 0 | - | ⏳ Pending |
| Bob4 | 0 | 0 | - | ⏳ Pending |
| Bob5 | 0 | 0 | - | ⏳ Pending |
| Benedict | 0 | 0 | - | ⏳ Pending |
| Chris | 0 | 0 | - | ⏳ Pending |
| Mary | 0 | 0 | - | ⏳ Pending |

*Updated by Nova during heartbeat checks.*

---

*This skill document is loaded into every agent session via OpenClaw workspace injection.*
