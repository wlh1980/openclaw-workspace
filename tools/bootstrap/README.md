# Bootstrap Scripts

## Claude-Mem (OpenClaw) one-command setup

```bash
bash tools/bootstrap/auto-setup-claude-mem.sh
```

### Optional env overrides

```bash
CLAUDE_MEM_DIR=/opt/claude-mem \
CLAUDE_MEM_REPO=https://github.com/thedotmack/claude-mem.git \
CLAUDE_MEM_PROJECT=openclaw \
RESTART_GATEWAY=1 \
bash tools/bootstrap/auto-setup-claude-mem.sh
```

### What the script does

1. installs base dependencies if needed
2. installs Bun if missing
3. backs up `~/.openclaw/openclaw.json`
4. clones/updates `claude-mem`
5. builds plugin package
6. installs/enables `claude-mem` plugin
7. enforces plugin config in `openclaw.json`
8. starts worker on port 37777
9. verifies health endpoint
10. optionally restarts gateway
