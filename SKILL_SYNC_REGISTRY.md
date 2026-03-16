# Skill Sync Registry

**Purpose:** Track skill usage and learning across all team agents for global synchronization.

**Last Updated:** 2026-03-15 16:45 UTC

---

## Active Skills (Team-Wide)

| Skill ID | Name | Version | Status | Adopted By | First Used | Last Sync |
|----------|------|---------|--------|------------|------------|-----------|
| `self-improving-agent` | Self-Improvement | 1.0.0 | ✅ Active | Nova, Bob1, Benedict | 2026-03-15 | 2026-03-15 16:40 UTC |
| `time-slot-scheduler` | Time-Slot Scheduling | 1.0.0 | ✅ Active | Nova, Bob1, Bob2, Bob3, Bob4, Bob5 | 2026-03-15 | 2026-03-15 16:35 UTC |
| `interrupt-protocol` | Interrupt Protocol | 1.0.0 | ✅ Active | All agents | 2026-03-15 | 2026-03-15 16:35 UTC |
| `continuity-guard` | Continuity Guard | 1.0.0 | ✅ Active | Nova | 2026-03-15 | 2026-03-15 16:39 UTC |

---

## Skill Adoption Matrix

| Agent | self-improving-agent | time-slot-scheduler | interrupt-protocol | continuity-guard |
|-------|---------------------|---------------------|-------------------|------------------|
| Nova | ✅ Owner | ✅ Trained | ✅ Trained | ✅ Owner |
| Bob1 | ✅ Required | ⏳ Pending | ⏳ Pending | ℹ️ Aware |
| Bob2 | ✅ Required | ⏳ Pending | ⏳ Pending | ℹ️ Aware |
| Bob3 | ✅ Required | ⏳ Pending | ⏳ Pending | ℹ️ Aware |
| Bob4 | ✅ Required | ⏳ Pending | ⏳ Pending | ℹ️ Aware |
| Bob5 | ✅ Required | ⏳ Pending | ⏳ Pending | ℹ️ Aware |
| Benedict | ✅ Required | ⏳ Pending | ⏳ Pending | ℹ️ Aware |
| Chris | ✅ Required | ⏳ Pending | ⏳ Pending | ℹ️ Aware |
| Mary | ✅ Required | ⏳ Pending | ⏳ Pending | ℹ️ Aware |

**Legend:**
- ✅ Owner - Skill owner, responsible for maintenance
- ✅ Required - Mandatory for all agents (HUBERT decision 2026-03-15)
- ⏳ Pending - Assigned but not yet used
- ℹ️ Aware - Knows about skill, not required

**Legend:**
- ✅ Trained - Agent has used skill and logged learnings
- ⏳ Pending - Skill assigned but not yet used
- ℹ️ Aware - Agent knows about skill but not required to use

---

## Skill Learning Propagation

### How Skills Spread

```
1. Agent A learns new skill usage
       ↓
2. Logs to .learnings/LEARNINGS.md (category: skill_usage)
       ↓
3. Heartbeat detects new skill learning
       ↓
4. Nova reviews and adds to Skill Sync Registry
       ↓
5. Weekly review: recommend skill to similar agents
       ↓
6. Skill adoption matrix updated
```

---

## Recent Skill Learnings

| Date | Agent | Skill | Learning | Status |
|------|-------|-------|----------|--------|
| 2026-03-15 16:40 | Nova | self-improving-agent | Integrated into team collaboration | ✅ Promoted |
| 2026-03-15 16:35 | Nova | time-slot-scheduler | Created config + task files | ✅ Active |
| 2026-03-15 16:35 | Nova | interrupt-protocol | P0-P3 priority matrix defined | ✅ Active |

---

## Skill Sync Protocol

### When Agent Learns New Skill

1. **Log Immediately** to `.learnings/LEARNINGS.md`:
   ```markdown
   ### [LRN-YYYYMMDD-XXX] Learned [Skill Name]
   - **Category:** skill_usage
   - **Skill ID:** [skill-id]
   - **Proficiency:** beginner | intermediate | advanced
   ```

2. **Update Adoption Matrix** (Nova does this)

3. **Share with Team** via hourly sync:
   - Mention skill in `bridge/HOURLY_SYNC_LOG.md`
   - Note any tips or gotchas

### When Skill Should Propagate

Nova recommends skill adoption when:
- ✅ Skill solved a recurring problem (3+ uses)
- ✅ Skill prevented a critical error
- ✅ Skill improved efficiency by >50%
- ✅ Skill is required for new workflow

---

## Skill Training Sessions

| Date | Skill | Trainer | Attendees | Recording |
|------|-------|---------|-----------|-----------|
| 2026-03-15 | self-improving-agent | Nova | All agents | `daily-summaries/2026-03-15.md` |
| 2026-03-15 | time-slot-scheduler | Nova | Bob1-5 | `daily-summaries/2026-03-15.md` |
| 2026-03-15 | interrupt-protocol | Nova | All agents | `daily-summaries/2026-03-15.md` |

---

## Skill Discovery Backlog

Skills to evaluate for team adoption:

| Skill | Source | Priority | Evaluated By | Status |
|-------|--------|----------|--------------|--------|
| `code-review-automation` | ClawHub | P2 | Bob1 | 📋 Backlog |
| `test-generation` | ClawHub | P2 | Bob4 | 📋 Backlog |
| `deployment-checklist` | ClawHub | P1 | Bob5 | 📋 Backlog |

---

*Updated by Nova during heartbeat checks. Weekly review every Sunday 20:00 SGT.*
