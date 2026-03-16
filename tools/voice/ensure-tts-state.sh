#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 <on|off|always|inbound|tagged>"
  exit 1
fi

STATE="$1"
case "$STATE" in
  on) STATE="always" ;;
  off|always|inbound|tagged) ;;
  *)
    echo "Invalid state: $STATE"
    exit 1
    ;;
esac

python3 - <<'PY' "$STATE"
import json,sys,os
state=sys.argv[1]

openclaw='/root/.openclaw/openclaw.json'
prefs='/root/.openclaw/settings/tts.json'

# update openclaw.json
with open(openclaw,'r',encoding='utf-8') as f:
    j=json.load(f)
j.setdefault('messages',{}).setdefault('tts',{})['auto']=state
with open(openclaw,'w',encoding='utf-8') as f:
    json.dump(j,f,ensure_ascii=False,indent=2)
    f.write('\n')

# update local prefs override
os.makedirs('/root/.openclaw/settings',exist_ok=True)
if os.path.exists(prefs):
    with open(prefs,'r',encoding='utf-8') as f:
        p=json.load(f)
else:
    p={}
p.setdefault('tts',{})['auto']=state
with open(prefs,'w',encoding='utf-8') as f:
    json.dump(p,f,ensure_ascii=False,indent=2)
    f.write('\n')

print('UPDATED openclaw.json messages.tts.auto =',state)
print('UPDATED tts.json tts.auto =',state)
PY

echo "Done. Current values:"
python3 - <<'PY'
import json
j=json.load(open('/root/.openclaw/openclaw.json'))
p=json.load(open('/root/.openclaw/settings/tts.json'))
print('openclaw.messages.tts.auto =',j.get('messages',{}).get('tts',{}).get('auto'))
print('prefs.tts.auto            =',p.get('tts',{}).get('auto'))
PY
