# CONFIG_MEMORY_CHANGE_SAFETY_SPEC.md

## Purpose
Prevent disconnection incidents during configuration and memory-architecture changes.

## Non-Negotiable Rules
1. No direct full rollout for config/memory changes.
2. Mandatory gray/canary first (small-scope, observable).
3. Always create a restorable config backup before any change.
4. Define rollback command/path before applying changes.
5. Verify channel continuity (Telegram) before marking success.

## Standard Change Procedure

### Step A — Pre-check
- Confirm current gateway status is healthy.
- Capture current critical settings snapshot.
- Create timestamped backup of `~/.openclaw/openclaw.json`.

### Step B — Gray/Canary
- Apply smallest possible change only.
- Restart/reload gateway.
- Verify:
  - gateway running
  - channel reachable
  - no critical errors in log
  - memory plugin status/health is normal (if involved)

### Step C — Soak Window
- Observe for 30–60 minutes.
- No severe error / no disconnection / no duplicate storm.

### Step D — Formalize
- Only after stable soak, finalize config changes.
- Write changelog in daily memory + long-term memory.
- Sync key policy updates to Bob and Benedict notes.

## Rollback Trigger
Rollback immediately if any of the following appears:
- disconnection from HUBERT
- repeated critical channel failures
- invalid config schema errors
- severe reply anomalies (duplicate storm / persistent failure)

## Communication Rule
When a risky change is in progress:
- explicitly notify HUBERT that system is in gray mode
- avoid concurrent unrelated changes
- provide concise status checkpoints
