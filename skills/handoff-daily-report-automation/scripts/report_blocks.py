#!/usr/bin/env python3
import argparse
from datetime import datetime, timezone

p = argparse.ArgumentParser(description='Generate handoff/hourly/daily report blocks')
p.add_argument('--type', choices=['handoff','hourly','daily'], required=True)
p.add_argument('--agent', default='')
p.add_argument('--to', default='')
p.add_argument('--task', default='')
p.add_argument('--progress', default='')
p.add_argument('--completed', default='')
p.add_argument('--inprogress', default='')
p.add_argument('--blockers', default='None')
p.add_argument('--next', dest='next_plan', default='')
args = p.parse_args()

now = datetime.now(timezone.utc)
ts = now.strftime('%Y-%m-%d %H:%M UTC')

if args.type == 'handoff':
    print(f'''## {ts} — Shift handoff
- from_agent: {args.agent}
- to_agent: {args.to}
- completed: {args.completed}
- in_progress: {args.inprogress}
- blockers: {args.blockers}
- first_next_action: {args.next_plan}
''')
elif args.type == 'hourly':
    print(f'''## {ts} — Hourly sync
- agent: {args.agent}
- task: {args.task}
- progress_percent: {args.progress}
- blockers: {args.blockers}
- next_hour_plan: {args.next_plan}
''')
else:
    print(f'''## Daily Summary — {now.strftime('%Y-%m-%d')} (UTC)
- completed: {args.completed}
- in_progress: {args.inprogress}
- blockers_risks: {args.blockers}
- next_actions: {args.next_plan}
- archive_status: pending_confirmation
''')
