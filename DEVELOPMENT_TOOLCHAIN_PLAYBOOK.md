# DEVELOPMENT_TOOLCHAIN_PLAYBOOK.md

## Principle
Tooling is not fixed forever. Continuously optimize based on quality, speed, stability, and cost.

## Stage-by-stage Toolchain

### Stage 0 — Requirement Intake & Evaluation
Goal: convert requests into actionable engineering tasks.
Tools:
- Requirement intake template (owner: Nova)
- Prioritization scoring (value/effort/risk)
- Technical feasibility review (owner: Bob1)
Output:
- Approved requirement card + owner skill tag

### Stage 1 — Product/UX Design
Goal: define user flow and interaction before coding.
Tools:
- Figma (prototype, interaction flow, handoff)
- Comment/review loops on prototype
Owner:
- Bob3 primary, Bob1 review
Output:
- Locked prototype + implementation notes

### Stage 2 — Development Implementation
Goal: implement frontend/backend modules.
Tools:
- qwen3-coder-plus (primary coding model)
- IDE + lint + formatter
- Branch/PR discipline (when Git workflow is active)
Owners:
- Bob2 backend, Bob3 frontend, Bob1 architecture gate
Output:
- Running code + commit/patch summary

### Stage 3 — QA & Verification
Goal: prove quality before rollout.
Tools:
- Playwright (E2E)
- Vitest/Jest + Testing Library (unit/component)
- Supertest/Pytest/Newman (API/regression)
- Optional k6 (performance)
Owner:
- Bob4 QA
Output:
- Test report + risk list + go/no-go recommendation

### Stage 4 — Gray Release
Goal: controlled low-risk rollout.
Tools:
- Gray/canary checklist
- Deployment scripts and environment checks
- Rollback runbook
Owner:
- Bob5 DevOps + Bob1 decision
Output:
- Gray checkpoint report + rollback readiness

### Stage 5 — Formal Release & Monitoring
Goal: stable production operation.
Tools:
- Monitoring + alerting baseline
- Incident runbook
- Daily summary and KPI tracking
Owners:
- Bob5 ops, Nova risk coordination
Output:
- Release closure summary + post-release observations

### Stage 6 — Continuous Optimization (Mandatory)
Goal: avoid tool stagnation.
Rules:
1) Keep useful tools, replace weak ones.
2) Quarterly tool review (or faster when pain appears).
3) Optimize for outcome, not tool loyalty.
4) Any major tool change follows gray rollout first.
Output:
- Tool improvement log + approved changes
