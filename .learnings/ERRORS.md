# Errors Log

Track command failures, exceptions, and operational errors for continuous improvement.

## Format

### [ERR-YYYYMMDD-XXX] Brief Description

- **Date:** YYYY-MM-DD HH:MM UTC
- **Agent:** [Agent ID]
- **Category:** [command_failure | integration_error | config_issue | timeout | permission_denied | other]
- **Status:** pending | in_progress | resolved | wont_fix
- **Related Task:** [Task ID if applicable]
- **Related Config:** [Config file if applicable]

#### Error Details
```
Actual error message or output
```

#### Root Cause
[Analysis of what caused the error]

#### Resolution
[How it was fixed, or link to fix commit]

#### Prevention
[What was changed to prevent recurrence]

---

## Entries

### [ERR-20260315-001] TTS Configuration Conflict

- **Date:** 2026-03-15 16:30 UTC
- **Agent:** Nova
- **Category:** config_issue
- **Status:** resolved
- **Related Config:** `/root/.openclaw/settings/tts.json`

#### Error Details
```
TTS not working despite messages.tts.auto=always in openclaw.json
```

#### Root Cause
Local override file `/root/.openclaw/settings/tts.json` had `tts.auto=off`, overriding main config.

#### Resolution
Synchronized both config files. Created validation script `tools/ops/validate-config.py`.

#### Prevention
Added TTS consistency check to config validator.

---

### [ERR-20260315-002] Bob-to-Nova Session Routing Failure

- **Date:** 2026-03-15 16:30 UTC
- **Agent:** Nova
- **Category:** integration_error
- **Status:** resolved
- **Related Config:** `AGENT_COMMUNICATION_PROTOCOL.md`

#### Error Details
```
Bob attempted sessions_send(label:"nora") and failed
```

#### Root Cause
Relying on label instead of sessionKey for routing.

#### Resolution
Updated protocol to require sessions_list refresh before sending. Added file bridge fallback.

#### Prevention
Added routing validation to agent-scheduler.py.

---

*Append new errors at the bottom. Update status when resolved.*
