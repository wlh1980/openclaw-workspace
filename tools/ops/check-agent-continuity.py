#!/usr/bin/env python3
"""
Agent Continuity Checker with Self-Improvement Integration
Checks agent activity, stall detection, and learning log review.
"""

import json
import os
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Optional

WORKSPACE = "/root/.openclaw/workspace"
LEARNINGS_DIR = os.path.join(WORKSPACE, ".learnings")
TASKS_DIR = os.path.join(WORKSPACE, "tasks")
BRIDGE_DIR = os.path.join(WORKSPACE, "bridge")

def load_markdown_sections(filepath: str) -> List[dict]:
    """Parse markdown file into entries"""
    if not os.path.exists(filepath):
        return []
    
    entries = []
    current_entry = None
    
    with open(filepath, 'r') as f:
        content = f.read()
    
    for line in content.split('\n'):
        if line.startswith('### [ERR-') or line.startswith('### [LRN-') or line.startswith('### [FEAT-'):
            if current_entry:
                entries.append(current_entry)
            current_entry = {'header': line, 'content': line + '\n'}
        elif current_entry:
            current_entry['content'] += line + '\n'
            
            # Parse status
            if '**Status:**' in line:
                status = line.split('**Status:**')[1].strip()
                current_entry['status'] = status
            
            # Parse date
            if '**Date:**' in line:
                date_str = line.split('**Date:**')[1].strip()
                current_entry['date'] = date_str
    
    if current_entry:
        entries.append(current_entry)
    
    return entries

def parse_date(date_str: str) -> Optional[datetime]:
    """Parse date string to datetime"""
    try:
        # Format: YYYY-MM-DD HH:MM UTC
        return datetime.strptime(date_str.replace(' UTC', ''), '%Y-%m-%d %H:%M')
    except:
        return None

def check_unresolved_errors() -> List[dict]:
    """Check for unresolved errors older than 24h"""
    errors_file = os.path.join(LEARNINGS_DIR, "ERRORS.md")
    entries = load_markdown_sections(errors_file)
    
    alerts = []
    now = datetime.utcnow()
    
    for entry in entries:
        status = entry.get('status', 'pending')
        if status == 'pending':
            date_str = entry.get('date', '')
            if date_str:
                entry_date = parse_date(date_str)
                if entry_date and (now - entry_date).total_seconds() > 86400:  # 24h
                    alerts.append({
                        'type': 'unresolved_error',
                        'severity': 'warning',
                        'entry': entry.get('header', 'Unknown'),
                        'age_hours': int((now - entry_date).total_seconds() / 3600)
                    })
    
    return alerts

def check_pending_learnings() -> List[dict]:
    """Check for pending learnings older than 7 days"""
    learnings_file = os.path.join(LEARNINGS_DIR, "LEARNINGS.md")
    entries = load_markdown_sections(learnings_file)
    
    alerts = []
    now = datetime.utcnow()
    
    for entry in entries:
        status = entry.get('status', 'pending')
        if status == 'pending':
            date_str = entry.get('date', '')
            if date_str:
                entry_date = parse_date(date_str)
                if entry_date and (now - entry_date).total_seconds() > 604800:  # 7 days
                    alerts.append({
                        'type': 'pending_learning',
                        'severity': 'info',
                        'entry': entry.get('header', 'Unknown'),
                        'age_days': int((now - entry_date).total_seconds() / 86400)
                    })
    
    return alerts

def detect_error_patterns() -> List[dict]:
    """Detect recurring error patterns (3+ similar errors in 7 days)"""
    errors_file = os.path.join(LEARNINGS_DIR, "ERRORS.md")
    entries = load_markdown_sections(errors_file)
    
    alerts = []
    now = datetime.utcnow()
    category_counts = {}
    
    for entry in entries:
        date_str = entry.get('date', '')
        if date_str:
            entry_date = parse_date(date_str)
            if entry_date and (now - entry_date).total_seconds() < 604800:  # 7 days
                # Extract category from content
                content = entry.get('content', '')
                if '**Category:**' in content:
                    category = content.split('**Category:**')[1].split('\n')[0].strip()
                    category_counts[category] = category_counts.get(category, 0) + 1
    
    for category, count in category_counts.items():
        if count >= 3:
            alerts.append({
                'type': 'error_pattern',
                'severity': 'critical',
                'category': category,
                'count': count,
                'message': f'{count} errors in category "{category}" in past 7 days'
            })
    
    return alerts

def check_agent_stall() -> List[dict]:
    """Check for agent stalls using time-slots.md"""
    slots_file = os.path.join(TASKS_DIR, "time-slots.md")
    alerts = []
    
    if not os.path.exists(slots_file):
        return alerts
    
    # Simple check - would need more sophisticated tracking in production
    # For now, just verify file exists and is recent
    
    mtime = os.path.getmtime(slots_file)
    age_hours = (datetime.utcnow() - datetime.fromtimestamp(mtime)).total_seconds() / 3600
    
    if age_hours > 2:  # Not updated in 2 hours
        alerts.append({
            'type': 'stale_time_slots',
            'severity': 'warning',
            'message': f'time-slots.md not updated in {int(age_hours)} hours'
        })
    
    return alerts

def check_skill_sync() -> List[dict]:
    """Check skill sync registry for pending adoptions"""
    registry_file = os.path.join(WORKSPACE, "SKILL_SYNC_REGISTRY.md")
    alerts = []
    
    if not os.path.exists(registry_file):
        return alerts
    
    with open(registry_file, 'r') as f:
        content = f.read()
    
    # Count pending adoptions
    pending_count = content.count('⏳ Pending')
    
    if pending_count > 5:  # More than 5 pending skill adoptions
        alerts.append({
            'type': 'skill_sync_backlog',
            'severity': 'info',
            'message': f'{pending_count} pending skill adoptions in registry',
            'pending_count': pending_count
        })
    
    return alerts

def run_continuity_check() -> dict:
    """Run all continuity checks"""
    results = {
        'timestamp': datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC'),
        'alerts': [],
        'summary': {
            'unresolved_errors': 0,
            'pending_learnings': 0,
            'error_patterns': 0,
            'stall_warnings': 0,
            'skill_sync_backlog': 0
        }
    }
    
    # Check unresolved errors
    error_alerts = check_unresolved_errors()
    results['alerts'].extend(error_alerts)
    results['summary']['unresolved_errors'] = len(error_alerts)
    
    # Check pending learnings
    learning_alerts = check_pending_learnings()
    results['alerts'].extend(learning_alerts)
    results['summary']['pending_learnings'] = len(learning_alerts)
    
    # Detect error patterns
    pattern_alerts = detect_error_patterns()
    results['alerts'].extend(pattern_alerts)
    results['summary']['error_patterns'] = len(pattern_alerts)
    
    # Check agent stall
    stall_alerts = check_agent_stall()
    results['alerts'].extend(stall_alerts)
    results['summary']['stall_warnings'] = len(stall_alerts)
    
    # Check skill sync
    skill_alerts = check_skill_sync()
    results['alerts'].extend(skill_alerts)
    results['summary']['skill_sync_backlog'] = len(skill_alerts)
    
    return results

def main():
    results = run_continuity_check()
    
    print("=" * 60)
    print("Agent Continuity Check")
    print(f"Timestamp: {results['timestamp']}")
    print("=" * 60)
    
    if not results['alerts']:
        print("\n✅ No issues detected")
    else:
        print(f"\n⚠️  Found {len(results['alerts'])} alerts:\n")
        for alert in results['alerts']:
            severity = alert.get('severity', 'info')
            icon = '🔴' if severity == 'critical' else '⚠️' if severity == 'warning' else 'ℹ️'
            print(f"{icon} [{severity.upper()}] {alert.get('type', 'unknown')}")
            if 'message' in alert:
                print(f"   {alert['message']}")
            if 'entry' in alert:
                print(f"   Entry: {alert['entry']}")
            if 'age_hours' in alert:
                print(f"   Age: {alert['age_hours']} hours")
            if 'age_days' in alert:
                print(f"   Age: {alert['age_days']} days")
            print()
    
    print("=" * 60)
    print("Summary:")
    print(f"  Unresolved errors (>24h): {results['summary']['unresolved_errors']}")
    print(f"  Pending learnings (>7d): {results['summary']['pending_learnings']}")
    print(f"  Error patterns detected: {results['summary']['error_patterns']}")
    print(f"  Stall warnings: {results['summary']['stall_warnings']}")
    print(f"  Skill sync backlog: {results['summary']['skill_sync_backlog']}")
    print("=" * 60)
    
    # Return non-zero if critical alerts
    critical_count = sum(1 for a in results['alerts'] if a.get('severity') == 'critical')
    return 1 if critical_count > 0 else 0

if __name__ == "__main__":
    sys.exit(main())
