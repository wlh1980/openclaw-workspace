# Learnings Log

Track corrections, knowledge gaps, best practices, and workflow improvements.

## Categories

| Category | Description |
|----------|-------------|
| `correction` | User corrected agent behavior |
| `knowledge_gap` | Discovered outdated or missing knowledge |
| `best_practice` | Found better approach |
| `workflow` | Process or automation improvement |
| `tool_gotcha` | Tool-specific tip or warning |
| `behavioral` | Agent behavior pattern |

## Format

### [LRN-YYYYMMDD-XXX] Brief Description

- **Date:** YYYY-MM-DD HH:MM UTC
- **Agent:** [Agent ID]
- **Category:** [correction | knowledge_gap | best_practice | workflow | tool_gotcha | behavioral]
- **Status:** pending | applied | promoted
- **Promoted To:** [File path if promoted]

#### Context
[What happened]

#### Learning
[What was learned]

#### Application
[How to apply this learning]

#### Promotion Target
[Which file this should be promoted to: SOUL.md | AGENTS.md | TOOLS.md | MEMORY.md]

---

## Entries

### [LRN-20260315-001] Security Policy: Never Use Open Group Policy

- **Date:** 2026-03-15 16:35 UTC
- **Agent:** Nova
- **Category:** best_practice
- **Status:** applied
- **Promoted To:** `config/agent-scheduler.json`, `openclaw.json`

#### Context
Security audit found `channels.feishu.groupPolicy="open"` and `channels.telegram.dmPolicy="open"`.

#### Learning
Open groupPolicy with elevated tools enabled creates high-impact attack surface. Always use allowlist/pairing for production.

#### Application
- Feishu: `groupPolicy: "allowlist"`
- Telegram: `dmPolicy: "pairing"`
- Discord: `groupPolicy: "allowlist"`

#### Promotion Target
Applied to configuration files.

---

### [LRN-20260315-002] Task Transparency Prevents Context Loss

- **Date:** 2026-03-15 16:35 UTC
- **Agent:** Nova
- **Category:** workflow
- **Status:** applied
- **Promoted To:** `tasks/time-slots.md`, `config/agent-scheduler.json`

#### Context
Team had no visibility into agent work schedules, causing interrupt conflicts.

#### Learning
Time-slot transparency + interrupt protocol prevents duplicate work and context loss.

#### Application
1. Each agent registers time slot before starting work
2. Mode indicates interruptibility (focused/deep_work/available)
3. P0 only interrupts focused mode
4. All interrupts logged to state-log.md

#### Promotion Target
Applied to task management system.

---

### [LRN-20260315-003] Self-Improvement Loop for Team Agents

- **Date:** 2026-03-15 16:40 UTC
- **Agent:** Nova
- **Category:** workflow
- **Status:** applied
- **Promoted To:** `AGENT_COLLABORATION_SKILL.md`

#### Context
Hubert requested team agents continuously improve capabilities.

#### Learning
Each agent should log errors, corrections, and best practices to shared `.learnings/` directory. Periodic review promotes individual learnings to team knowledge.

#### Application
1. Log every error to `.learnings/ERRORS.md`
2. Log every correction to `.learnings/LEARNINGS.md`
3. Heartbeat reviews unresolved entries
4. Weekly promotion session: move applicable learnings to AGENTS.md/TOOLS.md/SOUL.md

#### Promotion Target
This document.

---

### [LRN-20260315-004] Skill Global Sync for Team Coordination

- **Date:** 2026-03-15 16:45 UTC
- **Agent:** Nova
- **Category:** skill_usage
- **Status:** applied
- **Skill ID:** `skill-sync-protocol`
- **Promoted To:** `SKILL_SYNC_REGISTRY.md`

#### Context
Hubert requested skill usage synchronization across all collaborating agents.

#### Learning
When one agent learns a new skill or skill usage pattern, all agents should be notified and given opportunity to adopt. Central registry tracks adoption status.

#### Application
1. Create `SKILL_SYNC_REGISTRY.md` as central skill tracking
2. Log skill learnings with category `skill_usage`
3. Heartbeat checks for new skill learnings
4. Weekly review recommends skills for propagation
5. Update adoption matrix when agents trained

#### Promotion Target
This document + `SKILL_SYNC_REGISTRY.md`

---

### [LRN-20260315-005] Self-Improvement Mandatory for All Agents

- **Date:** 2026-03-15 16:45 UTC
- **Agent:** Nova
- **Category:** behavioral
- **Status:** applied
- **Promoted To:** `AGENT_COLLABORATION_SKILL.md`, `SKILL_SYNC_REGISTRY.md`

#### Context
HUBERT decided Self-Improvement Skill should be used by ALL team agents, not just Nova.

#### Learning
Self-improvement is most effective when entire team participates. Each agent logging errors and learnings creates collective intelligence.

#### Application
1. Update AGENT_COLLABORATION_SKILL.md to mark as mandatory
2. Update SKILL_SYNC_REGISTRY.md adoption matrix
3. Add compliance tracking table
4. Each agent must log to `.learnings/` directory
5. Heartbeat checks compliance daily

#### Promotion Target
`AGENT_COLLABORATION_SKILL.md` - Enforcement section

---

*Append new learnings at the bottom. Update status when applied or promoted.*
