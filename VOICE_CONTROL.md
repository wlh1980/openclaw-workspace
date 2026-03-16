# VOICE_CONTROL.md

## Purpose
Persistent execution rules for voice/TTS control in this chat.

## Rules

1. Default state
- Voice/TTS should be OFF unless HUBERT explicitly asks to enable it.

2. Enable command
- When HUBERT says phrases like:
  - 打开语音
  - 开语音
  - enable voice
  - turn on voice
- Execute BOTH:
  - set `/root/.openclaw/openclaw.json` -> `messages.tts.auto = always`
  - set `/root/.openclaw/settings/tts.json` -> `tts.auto = always`
- Then verify both values and confirm the final effective state in reply.

3. Disable command
- When HUBERT says phrases like:
  - 关闭语音
  - 关语音
  - disable voice
  - turn off voice
- Execute BOTH:
  - set `/root/.openclaw/openclaw.json` -> `messages.tts.auto = off`
  - set `/root/.openclaw/settings/tts.json` -> `tts.auto = off`
- Then verify both values and confirm the final effective state in reply.

4. Verification rule
After every voice toggle action, always do all of the following:
- verify `/root/.openclaw/openclaw.json` -> `messages.tts.auto`
- verify `/root/.openclaw/settings/tts.json` -> `tts.auto` (local override)
- check gateway/runtime status when needed
- tell HUBERT the final effective state clearly

5. Reliability rule
If a toggle appears not to take effect:
- inspect logs
- confirm both config sources (`openclaw.json` and `settings/tts.json`)
- restart gateway if needed
- run `tools/voice/ensure-tts-state.sh <state>` to force reconciliation
- report the root cause briefly

6. Priority
For this chat, HUBERT's direct voice on/off command overrides prior defaults.
