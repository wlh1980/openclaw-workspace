#!/usr/bin/env bash
set -euo pipefail

CMEM_DIR="${CLAUDE_MEM_DIR:-/opt/claude-mem}"
AUTO_HEAL="${AUTO_HEAL:-1}"

ok=1

if ! openclaw plugins info claude-mem >/dev/null 2>&1; then
  echo "[verify] claude-mem plugin not loaded"
  ok=0
fi

if ! curl -fsS http://127.0.0.1:37777/api/health >/tmp/claude-mem-health.json 2>/dev/null; then
  echo "[verify] worker health failed"
  ok=0
fi

if [[ "$ok" -eq 1 ]]; then
  echo "[verify] OK"
  cat /tmp/claude-mem-health.json
  exit 0
fi

if [[ "$AUTO_HEAL" != "1" ]]; then
  echo "[verify] NOT_OK (auto-heal disabled)"
  exit 1
fi

echo "[verify] attempting auto-heal"
openclaw plugins enable claude-mem || true
(cd "$CMEM_DIR" && npm run worker:restart) || true
openclaw gateway restart || true

sleep 2
curl -fsS http://127.0.0.1:37777/api/health >/tmp/claude-mem-health.json
openclaw plugins info claude-mem >/dev/null

echo "[verify] HEALED"
cat /tmp/claude-mem-health.json
