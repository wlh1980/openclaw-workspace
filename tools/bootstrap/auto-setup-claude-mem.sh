#!/usr/bin/env bash
set -euo pipefail

# Auto setup claude-mem for OpenClaw gateways
# Usage:
#   bash tools/bootstrap/auto-setup-claude-mem.sh
# Optional env:
#   CLAUDE_MEM_DIR=/opt/claude-mem
#   CLAUDE_MEM_REPO=https://github.com/thedotmack/claude-mem.git
#   CLAUDE_MEM_PROJECT=openclaw
#   RESTART_GATEWAY=1

CMEM_DIR="${CLAUDE_MEM_DIR:-/opt/claude-mem}"
CMEM_REPO="${CLAUDE_MEM_REPO:-https://github.com/thedotmack/claude-mem.git}"
CMEM_PROJECT="${CLAUDE_MEM_PROJECT:-openclaw}"
RESTART_GATEWAY="${RESTART_GATEWAY:-1}"

OPENCLAW_JSON="/root/.openclaw/openclaw.json"

log(){ echo "[claude-mem-bootstrap] $*"; }

need_cmd(){ command -v "$1" >/dev/null 2>&1 || { echo "Missing command: $1"; exit 1; }; }

install_base_deps(){
  if command -v apt-get >/dev/null 2>&1; then
    log "Installing base deps (git curl unzip)"
    apt-get update >/dev/null 2>&1 || true
    apt-get install -y git curl unzip >/dev/null 2>&1 || true
  fi
}

install_bun_if_missing(){
  if command -v bun >/dev/null 2>&1; then
    log "bun already installed: $(bun --version)"
    return
  fi
  log "Installing bun"
  curl -fsSL https://bun.sh/install | bash
  export PATH="$HOME/.bun/bin:$PATH"
  need_cmd bun
  log "bun installed: $(bun --version)"
}

backup_config(){
  local ts
  ts="$(date -u +%Y%m%d-%H%M%S)"
  cp "$OPENCLAW_JSON" "${OPENCLAW_JSON}.backup-${ts}"
  log "Backed up openclaw.json -> ${OPENCLAW_JSON}.backup-${ts}"
}

clone_or_update_repo(){
  if [[ -d "$CMEM_DIR/.git" ]]; then
    log "Updating existing repo: $CMEM_DIR"
    git -C "$CMEM_DIR" fetch --all --prune
    git -C "$CMEM_DIR" reset --hard origin/main
  else
    log "Cloning repo to $CMEM_DIR"
    mkdir -p "$(dirname "$CMEM_DIR")"
    git clone "$CMEM_REPO" "$CMEM_DIR"
  fi
}

build_repo(){
  log "Installing root deps"
  (cd "$CMEM_DIR" && npm install)
  log "Building OpenClaw plugin"
  (cd "$CMEM_DIR/openclaw" && npm install && npm run build)
}

install_plugin(){
  if openclaw plugins info claude-mem >/dev/null 2>&1; then
    log "Plugin claude-mem already present; skipping install"
  else
    log "Installing plugin from local path"
    openclaw plugins install "$CMEM_DIR/openclaw"
  fi
  log "Enabling plugin"
  openclaw plugins enable claude-mem
}

apply_plugin_config(){
  log "Ensuring plugin config in openclaw.json"
  python3 - <<'PY' "$OPENCLAW_JSON" "$CMEM_PROJECT"
import json,sys
path=sys.argv[1]
project=sys.argv[2]
with open(path,'r',encoding='utf-8') as f:
    j=json.load(f)
plugins=j.setdefault('plugins',{})
cmem=plugins.setdefault('claude-mem',{})
cmem['enabled']=True
cfg=cmem.setdefault('config',{})
cfg['project']=project
cfg['syncMemoryFile']=True
cfg['workerPort']=37777
with open(path,'w',encoding='utf-8') as f:
    json.dump(j,f,ensure_ascii=False,indent=2)
    f.write('\n')
print('updated',path)
PY
}

start_worker(){
  log "Starting/restarting claude-mem worker"
  (cd "$CMEM_DIR" && npm run worker:restart)
}

verify_health(){
  log "Verifying worker health"
  curl -fsS http://127.0.0.1:37777/api/health >/tmp/claude-mem-health.json
  cat /tmp/claude-mem-health.json
}

restart_gateway_if_needed(){
  if [[ "$RESTART_GATEWAY" == "1" ]]; then
    log "Restarting OpenClaw gateway"
    openclaw gateway restart >/dev/null 2>&1 || true
    openclaw gateway status >/dev/null 2>&1 || true
  fi
}

main(){
  need_cmd python3
  need_cmd npm
  need_cmd git
  need_cmd curl

  install_base_deps
  install_bun_if_missing
  backup_config
  clone_or_update_repo
  build_repo
  install_plugin
  apply_plugin_config
  start_worker
  verify_health
  restart_gateway_if_needed

  log "SUCCESS: claude-mem setup completed"
  log "Next checks: openclaw plugins info claude-mem && curl http://127.0.0.1:37777/api/health"
}

main "$@"
