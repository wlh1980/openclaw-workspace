# Feature Requests

Track user-requested capabilities and enhancements.

## Format

### [FEAT-YYYYMMDD-XXX] Brief Description

- **Date:** YYYY-MM-DD HH:MM UTC
- **Requested By:** [User/Agent]
- **Priority:** P0 | P1 | P2 | P3
- **Status:** pending | approved | in_progress | completed | wont_fix
- **Assigned To:** [Agent ID]

#### Description
[What is requested]

#### Use Case
[Why this is needed]

#### Implementation Notes
[Technical approach]

#### Completion
[Link to implementation or reason for wont_fix]

---

## Entries

### [FEAT-20260315-001] Agent Time-Slot Transparency

- **Date:** 2026-03-15 16:20 UTC
- **Requested By:** HUBERT
- **Priority:** P0
- **Status:** completed
- **Assigned To:** Nova

#### Description
Each agent's work time slots should be visible. Only urgent/important tasks can interrupt focused work.

#### Use Case
Prevent context switching, enable focused deep work, reduce duplicate notifications.

#### Implementation Notes
Created `tasks/time-slots.md` and `config/agent-scheduler.json` with mode definitions.

#### Completion
Implemented 2026-03-15 16:35 UTC.

---

### [FEAT-20260315-002] Task Queue Visibility

- **Date:** 2026-03-15 16:21 UTC
- **Requested By:** HUBERT
- **Priority:** P0
- **Status:** completed
- **Assigned To:** Nova

#### Description
Tasks should be queued and visible. Non-urgent tasks wait their turn.

#### Use Case
Prevent task overload, ensure fair scheduling, track pending work.

#### Implementation Notes
Created `tasks/queue.md` and `config/queue-policy.json`.

#### Completion
Implemented 2026-03-15 16:35 UTC.

---

### [FEAT-20260315-003] Team Self-Improvement System

- **Date:** 2026-03-15 16:35 UTC
- **Requested By:** HUBERT
- **Priority:** P1
- **Status:** in_progress
- **Assigned To:** Nova

#### Description
Integrate self-improving-agent skill into team collaboration. Each agent logs learnings and errors for continuous capability improvement.

#### Use Case
Team agents continuously improve through shared learning. Prevents repeating mistakes.

#### Implementation Notes
1. Create `.learnings/` directory
2. Integrate into heartbeat workflow
3. Add promotion session for weekly review

#### Completion
In progress.

---

*Append new feature requests at the bottom.*
