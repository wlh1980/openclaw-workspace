# PENDING_TASKS.md

## User-visible pending items

1) Lark integration
- Status: Pending
- Blocker: waiting for HUBERT to provide credentials/API key
- Next action: once key is provided, proceed with connection and validation

2) GitHub two-project onboarding
- Status: Pending input
- Blocker: waiting for HUBERT to provide the 2 repository/project links
- Next action: learn both projects, then propose whether configuration/automation setup is needed

3) Baseline extensions for future environments
- Status: Pending
- Scope:
  - Brave Search baseline configuration
  - Element voice integration capability
- Goal: include these in bottom-layer reusable setup pack

4) Qwen Code auth-type enablement (long-term)
- Status: Pending trigger
- Trigger condition: Qwen Code supports/stabilizes auth-type configuration in our environment
- Next action: once available, configure auth type, run gray CLI test for Bob, and decide whether to adopt as auxiliary coding path

5) GitLab integration + safe auto-publish pipeline (deferred)
- Priority: Low (deferred by HUBERT)
- Status: On hold until SKU completion
- Scope when resumed: token/project binding, CI/CD gates, staged deploy, manual prod approval, rollback + notifications

6) Java specialist agent (conditional)
- Trigger: business-logic layer becomes highly complex (high concurrency/transaction/governance)
- Status: Planned for future expansion, not active now
- Owner: Nova + Bob1 evaluation before onboarding

7) Proactive progress-update mechanism (deferred)
- Mode: extend handoff-daily-report-automation
- Trigger set: milestone/risk/ETA/stage-change + inactivity reminder
- Start condition: after both pilot skills complete Stage-3 gate

8) Bob model cost/quality gray evaluation (due: 2026-03-17)
- Current gray combo:
  - Bob1 (builder): qwen3-coder-plus
  - Bob2/Bob3/Bob4/Bob5: qwen3-coder-next
- Evaluation after 2 days: quality, cost trend, speed (secondary)
- Evaluation priority: accuracy first, speed secondary
- Decision gate: whether Bob1 keeps coder-plus or also moves to coder-next

9) Lark daily-operations automation skill (new)
- Objective: build a gog-like automation skill for Lark-centric workflows
- Suggested scope: message triage, daily summary push, schedule reminders, docs/task sync
- Priority: deferred
- Status: On hold until Lark integration is fully connected and validated

10) P0/P1 hardening checklist gray run (2 days)
- Document: P0P1_HARDENING_CHECKLIST_GRAY.md
- Window: 2026-03-15 to 2026-03-17
- Gate: evaluate after 2 days, then formal release decision
