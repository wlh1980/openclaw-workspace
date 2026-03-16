# AGENT_REGISTRY.md

## Canonical Coordinator
- Nova (primary coordinator)

## Management Model (approved)
- Nova: strategy, prioritization, cross-team orchestration, risk control
- Bob1-Architect: engineering lead for all development pod execution
- Rule: development decisions route through Bob1; business priority routes through Nova/HUBERT

## Active Agents

| Agent | Role | Expertise Level | Status |
|-------|------|-----------------|--------|
| Bob1-Architect (builder) | Engineering Lead | 专家级 | Active |
| Bob2-Backend | Backend Development | 熟练级 | Active |
| Bob3-Frontend | Frontend Development | 熟练级 | Active |
| Bob4-QA | Quality Assurance | 熟练级 | Active |
| Bob5-DevOps | DevOps | 熟练级 | Active |
| Benedict | Product Learning Specialist | 专家级 | Active |
| **Mary** | **全球餐饮 SaaS 市场营销与销售专家** | **专家级 (20+ 年)** | **Production** |
| Chris | Customer Success Agent | 熟练级 | Active |

## Current Rollout State
- All agents are in gray rollout mode
- Development pod baseline model: qwen3-coder-plus (with fallback)

## Canonical Session Target for Nova
- `agent:main:telegram:direct:8224908840`

## Bridge Paths
- Bob -> Nova: `/root/.openclaw/workspace/bridge/bob_to_nova.md`
- Nova -> Bob: `/root/.openclaw/workspace/bridge/nova_to_bob.md`
- Benedict -> Nova: `/root/.openclaw/workspace/bridge/benedict_to_nova.md`
- Nova -> Benedict: `/root/.openclaw/workspace/bridge/nova_to_benedict.md`
- Mary -> Nova: `/root/.openclaw/workspace/bridge/mary_to_nova.md`
- Nova -> Mary: `/root/.openclaw/workspace/bridge/nova_to_mary.md`
- Chris -> Nova: `/root/.openclaw/workspace/bridge/chris_to_nova.md`
- Nova -> Chris: `/root/.openclaw/workspace/bridge/nova_to_chris.md`

## Onboarding Rule for New Agents
Any new agent must be added here before production collaboration.

## Communication Surface Policy (HUBERT approved)
- HUBERT communicates externally only with Nova and Bob1.
- Bob2/Bob3/Bob4/Bob5 operate as internal execution roles under Bob1; no separate HUBERT-facing channels required.
- Nova and Bob1 provide consolidated updates to HUBERT.

## Future New-Agent Definition Rule (HUBERT)
Any new agent onboarding is incomplete unless ALL are defined:
1) Role/profile (position, scope, KPI, deliverables)
2) Skill assignment matrix entry
3) Communication/reporting path to Nova
4) Notion enterprise page style mapping

## Mandatory Skills for All Agents (2026-03-15)
All active agents must follow:
1) **Self-Improvement Skill** - Log errors/corrections to `.learnings/` (see `AGENT_COLLABORATION_SKILL.md`)
2) **Time-Slot Transparency** - Register work slots in `tasks/time-slots.md`
3) **Interrupt Protocol** - Follow P0-P3 priority rules from `config/task-priority-rules.json`
4) **Hourly Sync** - Report progress to `bridge/HOURLY_SYNC_LOG.md` during active work
5) **Daily Summary** - Archive daily work to `daily-summaries/YYYY-MM-DD.md`
6) **Skill Sync** - Share skill learnings via `SKILL_SYNC_REGISTRY.md`

## Skill Sync Registry
- Central tracking: `SKILL_SYNC_REGISTRY.md`
- Adoption matrix shows which agents have learned each skill
- New skill learnings logged with category `skill_usage`
- Weekly review identifies propagation opportunities
