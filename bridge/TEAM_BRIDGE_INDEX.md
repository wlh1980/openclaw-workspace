# TEAM_BRIDGE_INDEX

**Generated:** 2026-03-15 08:53 UTC  
**Last Updated:** 2026-03-16 11:15 UTC

## 📚 Canonical Documents
- **TEAM_INTRODUCTION.md** — Official agent roster, roles, and collaboration guide (START HERE)
- **AGENT_REGISTRY.md** — Canonical coordinator and active agents list
- **AGENT_COLLABORATION_SKILL.md** — Self-improvement and cross-agent collaboration spec

## Agents
| Agent | Role | Workspace | Reports To |
|-------|------|-----------|------------|
| Nova | Executive Coordinator | `/root/.openclaw/workspace` | HUBERT |
| Bob1-Architect | Engineering Lead | `/root/.openclaw/workspace-builder` | Nova |
| Bob2 | Backend Dev | `/root/.openclaw/workspace-bob2` | Bob1 |
| Bob3 | Frontend Dev | `/root/.openclaw/workspace-bob3` | Bob1 |
| Bob4 | QA | `/root/.openclaw/workspace-bob4` | Bob1 |
| Bob5 | DevOps | `/root/.openclaw/workspace-bob5` | Bob1 |
| Benedict | Product Learning | `/root/.openclaw/workspace-benedict` | Nova |
| Mary | Marketing/Sales | `/root/.openclaw/workspace-mary` | Nova |
| Chris | Customer Success | `/root/.openclaw/workspace-chris` | Nova |

## Bridge Files
- Use `<from>_to_<to>.md` for peer handoffs and learning sync
- Use `TEAM_LEARNING_TEMPLATE.md` format for consistent cross-learning notes
- All bridge files located in `/root/.openclaw/workspace/bridge/`

## Communication Protocol
1. Check your `nova_to_<you>.md` for directives from Nova
2. Report progress to `<you>_to_nova.md`
3. Use `<you>_to_<other>.md` for cross-agent collaboration
4. Log hourly sync to `HOURLY_SYNC_LOG.md`
5. Archive daily summaries to `daily-summaries/YYYY-MM-DD.md`
