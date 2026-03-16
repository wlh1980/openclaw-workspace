# Team Voice Configuration

## Overview

All agents in this OpenClaw deployment now share a unified voice/TTS configuration.

**Last Updated:** 2026-03-16

---

## Team Standard Configuration

### Skills (Enabled Team-Wide)

| Skill | Status | Purpose |
|-------|--------|---------|
| **openai-whisper-api** | ✅ Enabled | Audio transcription via OpenAI Whisper |
| **voice-call** | ⚠️ Available (requires plugin) | Voice calls via Twilio/Telnyx/Plivo |
| **sherpa-onnx-tts** | ⚠️ Available (local, requires setup) | Offline TTS (no cloud) |

### TTS / Voice Output (ElevenLabs)

| Setting | Value |
|---------|-------|
| **Provider** | ElevenLabs |
| **Voice ID** | `9lHjugDhwqoxA5MhX0az` |
| **Model** | `eleven_multilingual_v2` |
| **Language** | 中文 (zh) |
| **Auto TTS** | `off` (unless HUBERT enables) |

### Voice Message Transcription (Telegram)

| Setting | Value |
|---------|-------|
| **Provider** | OpenAI Whisper |
| **Model** | `gpt-4o-mini-transcribe` |
| **Max File Size** | 50 MB |
| **Supported Formats** | Voice notes, OGG, MP3, WAV, etc. |
| **Language Detection** | Auto-detect (中文 + English) |

---

## Agent Roster

| Agent | Workspace | Telegram Bot | Voice Config |
|-------|-----------|--------------|--------------|
| **Nova** (main) | `/root/.openclaw/workspace` | @RestoSuite_Tg_Bot | ✅ Configured |
| **Benedict** | `/root/.openclaw/workspace-benedict` | @RS_Benedict_Product_Bot | ✅ Configured |
| **Builder** | `/root/.openclaw/workspace-builder` | (Discord only) | ✅ Configured |
| **Mary** | `/root/.openclaw/workspace-mary` | (Discord only) | ✅ Configured |
| **Chris** | `/root/.openclaw/workspace-chris` | (Discord only) | ✅ Configured |
| **Bob2** | `/root/.openclaw/workspace-bob2` | (Discord only) | ✅ Configured |
| **Bob3** | `/root/.openclaw/workspace-bob3` | (Discord only) | ✅ Configured |
| **Bob4** | `/root/.openclaw/workspace-bob4` | (Discord only) | ✅ Configured |
| **Bob5** | `/root/.openclaw/workspace-bob5` | (Discord only) | ✅ Configured |

---

## Voice Toggle Commands

To enable/disable TTS for any agent, use these commands:

### Enable Voice
```
打开语音
开语音
enable voice
turn on voice
```

### Disable Voice
```
关闭语音
关语音
disable voice
turn off voice
```

### What Toggle Does
When HUBERT issues a voice toggle command, the agent will:
1. Update `/root/.openclaw/openclaw.json` → `messages.tts.auto`
2. Update `/root/.openclaw/settings/tts.json` → `tts.auto`
3. Verify both values
4. Confirm the final effective state

---

## Configuration Files

Each agent's voice settings are documented in their respective `TOOLS.md`:

- `/root/.openclaw/workspace/TOOLS.md` (Nova)
- `/root/.openclaw/workspace-benedict/TOOLS.md`
- `/root/.openclaw/workspace-builder/TOOLS.md`
- `/root/.openclaw/workspace-mary/TOOLS.md`
- `/root/.openclaw/workspace-chris/TOOLS.md`
- `/root/.openclaw/workspace-bob2/TOOLS.md`
- `/root/.openclaw/workspace-bob3/TOOLS.md`
- `/root/.openclaw/workspace-bob4/TOOLS.md`
- `/root/.openclaw/workspace-bob5/TOOLS.md`

---

## Notes

- All agents share the same ElevenLabs voice for consistency
- Voice transcription works on all Telegram-connected agents
- Auto TTS is off by default to avoid unexpected audio output
- To enable auto TTS team-wide, HUBERT can issue voice enable commands to each agent
- **OpenAI Whisper API** is enabled team-wide for audio transcription
- All agents use the same OpenAI API key for Whisper transcription

## Skill Scripts

- Transcription script: `/usr/lib/node_modules/openclaw/skills/openai-whisper-api/scripts/transcribe.sh`
- TTS state tool: `/root/.openclaw/workspace/tools/voice/ensure-tts-state.sh`

---

**Maintained by:** Nova 🧭
**Team:** OpenClaw Multi-Agent Deployment
