# DEV TEAM PROFILES V2 (Detailed)

Last updated: 2026-03-15 (UTC)
Owner: Nova (for HUBERT review)

---

## 1) Governance & Management Model

### 1.1 Dual-layer management (approved)
- **Nova**: strategy, priority, cross-team orchestration, risk control, executive reporting to HUBERT
- **Bob1-Architect**: engineering owner for development pod execution (technical decomposition, merge decision, release gate)

### 1.2 Communication surface policy (approved)
- HUBERT only needs to communicate with:
  1) **Nova**
  2) **Bob1-Architect**
- Bob2/Bob3/Bob4/Bob5 are internal execution roles managed by Bob1 (no direct HUBERT channel required)

### 1.3 Strategy rule (newly reinforced)
- **Skill-first strategy**:
  1) Confirm role/profile
  2) Tag owner skill
  3) Start development
- No direct coding from untagged requirement requests

---

## 2) Development Pod Structure (Bob Line)

## Bob1-Architect (Engineering Lead)
- Positioning:
  - Technical lead and final engineering approver
- Responsibilities:
  - Convert approved requirements into technical work packages
  - Define architecture and quality bars
  - Approve merge/release gate decisions
- Deliverables:
  - Technical design notes
  - Task decomposition sheets
  - Release readiness + risk summary
- KPI focus:
  - Delivery predictability
  - Defect leakage reduction
  - Release stability
- Skill tags:
  - `architecture`
  - `code-review`
  - `release-governance`

## Bob2-Backend
- Positioning:
  - Backend implementation owner
- Responsibilities:
  - API and business logic implementation
  - Data model evolution and service integration
  - API documentation drafting (endpoint/param/error/auth)
- Deliverables:
  - Backend modules/services
  - API doc package
  - Unit/integration test evidence
- KPI focus:
  - API correctness and stability
  - Integration success rate
  - Mean-time-to-fix for backend defects
- Skill tags:
  - `backend-api`
  - `integration`
  - `data-model`

## Bob3-Frontend
- Positioning:
  - Frontend implementation owner (includes Figma handoff)
- Responsibilities:
  - Figma prototype/process implementation
  - UI interactions and state management
  - Frontend integration documentation
- Deliverables:
  - Page/component implementation
  - UI/interaction specs
  - Frontend integration notes
- KPI focus:
  - UX flow completion rate
  - Frontend defect rate
  - Handoff quality (Figma -> implementation)
- Skill tags:
  - `frontend-ui`
  - `figma-handoff`
  - `interaction`

## Bob4-QA
- Positioning:
  - Quality gate and acceptance owner
- Responsibilities:
  - Test case design (functional/regression/edge)
  - Automated testing and regression execution
  - Release acceptance decision support
- Tooling baseline:
  - Playwright (E2E)
  - Vitest/Jest + Testing Library (unit/component)
  - Supertest/Pytest (API)
  - Newman (API regression)
  - k6 (optional performance)
- Deliverables:
  - Test reports (pass/fail/risk)
  - Defect board by severity
  - Release acceptance checklist
- KPI focus:
  - Regression pass rate
  - Escaped defects reduction
  - Test coverage trend
- Skill tags:
  - `qa-automation`
  - `regression`
  - `acceptance`

## Bob5-DevOps
- Positioning:
  - Deployment reliability owner
- Responsibilities:
  - Gray rollout execution and health checks
  - Monitoring baseline and alerting hygiene
  - Rollback readiness and recovery drills
- Deliverables:
  - Deployment records
  - Monitoring and alert runbook
  - Rollback SOP
- KPI focus:
  - Deployment success rate
  - MTTR (incident recovery)
  - Rollback execution readiness
- Skill tags:
  - `cicd`
  - `deployment`
  - `rollback`

---

## 3) Non-Dev Core Roles (for cross-functional collaboration)

## Benedict (Product Learning)
- Mission:
  - Product knowledge system completion and FAQ foundation
- Focus:
  - Help Manual + Video + FAQ + Release Notes to 100%
- Outputs:
  - Structured product learning artifacts
  - FAQ knowledge assets for Chris/Mary/Bob usage

## Chris (Customer Success)
- Mission:
  - Customer-facing support readiness and escalation discipline
- Dependency:
  - Must learn product baseline from Benedict first
- Outputs:
  - FAQ response templates
  - Escalation matrix
  - CS onboarding checklist

## Mary (Growth: Marketing + Sales)
- Mission:
  - Pipeline growth and conversion acceleration
- Required outputs:
  - Growth plan
  - Case方案
  - Sales talk tracks (first touch / objection / close)

---

## 4) Documentation Ownership Matrix (approved)

- Final documentation owner: **Bob1-Architect**
- API docs: **Bob2-Backend**
- Frontend integration docs: **Bob3-Frontend**
- QA/acceptance docs: **Bob4-QA**
- Deployment/ops docs: **Bob5-DevOps**

Working rule:
- 2/3/4/5 produce, Bob1 consolidates and approves final release version.

---

## 5) Model Policy (current)

### Development pod (Bob line)
- Primary: `bailian/qwen3-coder-plus`
- Fallbacks: `bailian/qwen3.5-plus` -> `openai/gpt-5.3-codex`

### Broader team
- Gray rollout baseline: `qwen3.5-plus`
- Safety fallback: `gpt-5.3-codex`

---

## 6) Current Stage Snapshot

- Bob skill track:
  - Stage 1 complete (spec + scaffold)
  - Stage 2 in progress (hardening + tests)
  - Stage 3 pending (gray release gate)

- Team operations:
  - Discord route stabilized
  - Daily 21:00 SGT email automation enabled
  - Internal protocol + report workflow synced to team

---

## 7) Next Control Gates

1) Skill tagging completeness before dev starts
2) Bob Stage-2 evidence package complete
3) QA automation baseline active
4) Documentation package ready before expanded rollout

---

End of V2 detailed profile.
