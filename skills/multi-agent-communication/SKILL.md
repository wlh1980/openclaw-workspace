# Multi-Agent Communication Skill

**Version:** 1.0.0  
**Author:** Bob1-Architect (for HUBERT)  
**Date:** 2026-03-16  
**Status:** Development

---

## Purpose

Enable seamless communication and coordination between multiple AI agents in the OpenClaw ecosystem.

## Scope

This skill provides:
- Inter-agent messaging protocols
- Session routing and management
- Bridge file handoff mechanisms
- Learning sync across agents

## Core Components

### 1. Communication Protocols

- **Primary Route:** `sessions_send(sessionKey:...)` 
- **Fallback Route:** Bridge files (`/root/.openclaw/workspace/bridge/*.md`)
- **Deprecated:** `sessions_send(label:...)` (no longer supported)

### 2. Session Management

- `sessions_list` — View active/recent sessions
- `sessions_history` — Read another session's transcript
- `sessions_send` — Send message to another session
- `sessions_spawn` — Spawn sub-agent for background work

### 3. Bridge File System

Location: `/root/.openclaw/workspace/bridge/`

Naming convention: `<from>_to_<to>.md`

Examples:
- `bob_to_nova.md` — Bob → Nova handoff
- `mary_to_benedict.md` — Mary → Benedict learning sync
- `HOURLY_SYNC_LOG.md` — Central hourly reporting ledger

## Usage

### When to Use This Skill

1. **Need to notify another agent** — Use `sessions_send` or bridge file
2. **Session routing fails** — Fallback to bridge file handoff
3. **Sharing learnings** — Use bridge files + `.learnings/` sync
4. **Coordinating multi-agent tasks** — Use this protocol

### Example Workflow

```markdown
# Bob needs to notify Nova about completed task

# Option 1: Session routing (preferred)
sessions_list → find sessionKey
sessions_send(sessionKey:"agent:main:telegram:direct:8757396680", message: "Task completed")

# Option 2: Bridge file (fallback)
Write to: /root/.openclaw/workspace/bridge/bob_to_nova.md
```

## Integration with Self-Improvement

All agents using this skill should also use `self-improving-agent`:
- Log communication failures to `.learnings/ERRORS.md`
- Log protocol improvements to `.learnings/LEARNINGS.md`
- Share learnings via bridge files

## Testing Checklist

- [ ] Session routing works (sessions_list → sessions_send)
- [ ] Bridge file handoff works
- [ ] Cross-agent learning sync works
- [ ] Hourly reporting to HOURLY_SYNC_LOG.md works
- [ ] Error handling and fallback works

## Rollout Plan

1. **Gray Phase** (Current)
   - Test with Bob1 ↔ Nova communication
   - Validate session routing + bridge fallback
   - Document edge cases

2. **Production Phase** (Pending)
   - Roll out to all 9 agents
   - Enable hourly reporting requirement
   - Monitor for 48 hours

## Known Issues

- `sessions_send(label:...)` is deprecated — use sessionKey instead
- Session routing can fail if target session is inactive — always have bridge file fallback
- Bridge files require manual cleanup — implement auto-archival

## References

- `AGENT_COLLABORATION_SKILL.md` — Core collaboration spec
- `AGENT_REGISTRY.md` — Active agents list
- `SELF_IMPROVEMENT_SKILL.md` — Continuous improvement workflow

---

**Status:** Ready for gray testing  
**Next Step:** Test Bob1 ↔ Nova communication, then expand to all agents
