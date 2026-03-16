#!/usr/bin/env python3
import argparse
from datetime import datetime, timezone

p = argparse.ArgumentParser(description='Generate a standardized learning checkpoint block')
p.add_argument('--agent', required=True)
p.add_argument('--progress', required=True)
p.add_argument('--learned', default='')
p.add_argument('--evidence', default='')
p.add_argument('--blockers', default='None')
p.add_argument('--next', dest='next_plan', default='Continue next module sweep')
args = p.parse_args()

now = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
print(f'''## {now} — Learning checkpoint
- learner_agent: {args.agent}
- progress_percent: {args.progress}
- newly_learned: {args.learned}
- evidence_files: {args.evidence}
- blockers: {args.blockers}
- next_hour_plan: {args.next_plan}
''')
