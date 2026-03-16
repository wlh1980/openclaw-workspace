# FOUNDATION_REPLICATION_GUARDRAILS.md

## Purpose
Prevent recurring issues when cloning/migrating the OpenClaw foundation to new environments.

## Critical Guardrail: TTS Dual-Source Consistency

### Problem We Hit
`openclaw.json` had `messages.tts.auto=always`, but local override file
`/root/.openclaw/settings/tts.json` had `tts.auto=off`.
Result: voice output was silently disabled even though main config looked correct.

### Permanent Rule
Whenever enabling/disabling voice, update BOTH:
1. `/root/.openclaw/openclaw.json` -> `messages.tts.auto`
2. `/root/.openclaw/settings/tts.json` -> `tts.auto`

### Enforcement
Use:
- `tools/voice/ensure-tts-state.sh always`
- `tools/voice/ensure-tts-state.sh off`

### Verification Checklist (must pass)
- [ ] `openclaw.json` and `tts.json` are consistent
- [ ] gateway status is running
- [ ] send one short voice test and confirm playback
- [ ] confirm no duplicate / no long delay

## Replication Minimum Checklist
- [ ] Model defaults pinned (avoid unstable defaults)
- [ ] Agent routing isolation (Nova/Bob/Benedict entry separation)
- [ ] SMTP baseline + dedupe send tool available
- [ ] TTS dual-source consistency enforced
- [ ] heartbeat monitoring rules copied
- [ ] claude-mem one-command bootstrap available (`tools/bootstrap/auto-setup-claude-mem.sh`)
- [ ] Brave Search baseline config notes included (country codes: use supported values such as `US`/`ALL`; `SG` is invalid in Brave API)
- [ ] Element voice integration checklist included
