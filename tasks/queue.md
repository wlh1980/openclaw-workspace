# Task Queue

Last updated: 2026-03-15 16:35 UTC

## Queue

| Position | Task ID | Description | Assigned To | Priority | Est. Duration | Queued Since | Status |
|----------|---------|-------------|-------------|----------|---------------|--------------|--------|
| - | - | - | - | - | - | - | - |

## Queue Rules
- P0 tasks bypass queue (immediate assignment)
- P1 tasks jump to front after current time slot ends
- P2/P3 tasks follow FIFO
- Queue is reviewed every hour by Nova

## Auto-Assignment
- Enabled: Yes
- Reviewer: Nova
- Review Interval: 60 minutes
- Stale Task Threshold: 24 hours

---

*Managed by queue-policy.json configuration*
