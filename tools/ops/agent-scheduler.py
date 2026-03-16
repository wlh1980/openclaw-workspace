#!/usr/bin/env python3
"""
Agent Scheduler - Time-slot management and interrupt handling
Reads configuration from /root/.openclaw/workspace/config/
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional

CONFIG_DIR = "/root/.openclaw/workspace/config"
TASKS_DIR = "/root/.openclaw/workspace/tasks"

def load_config(name: str) -> dict:
    """Load configuration file"""
    path = os.path.join(CONFIG_DIR, f"{name}.json")
    with open(path, 'r') as f:
        return json.load(f)

def get_agent_state(agent_id: str) -> dict:
    """Get current agent state from time-slots.md"""
    slots_file = os.path.join(TASKS_DIR, "time-slots.md")
    if not os.path.exists(slots_file):
        return {"mode": "available", "current_task": None, "next_available": datetime.now()}
    
    # Parse time-slots.md to find agent state
    with open(slots_file, 'r') as f:
        content = f.read()
    
    # Simple parsing - find agent row
    for line in content.split('\n'):
        if agent_id in line and '|' in line:
            parts = line.split('|')
            if len(parts) >= 5:
                mode = parts[3].strip()
                task = parts[2].strip() if parts[2].strip() else None
                return {"mode": mode, "current_task": task}
    
    return {"mode": "available", "current_task": None}

def can_interrupt(agent_id: str, priority: str) -> bool:
    """Check if agent can be interrupted based on mode and priority"""
    scheduler_config = load_config("agent-scheduler")
    priority_config = load_config("task-priority-rules")
    
    agent_config = scheduler_config["agents"].get(agent_id, {})
    default_mode = agent_config.get("default_mode", "available")
    
    # Get current mode from state
    state = get_agent_state(agent_id)
    current_mode = state.get("mode", default_mode)
    
    mode_config = scheduler_config["modes"].get(current_mode, {})
    allowed_priorities = mode_config.get("allowed_interrupt_priorities", ["P0"])
    
    return priority in allowed_priorities

def validate_task_assignment(agent_id: str, priority: str) -> dict:
    """Validate if a task can be assigned to an agent"""
    scheduler_config = load_config("agent-scheduler")
    
    agent_config = scheduler_config["agents"].get(agent_id, {})
    max_concurrent = agent_config.get("max_concurrent_tasks", 1)
    
    # Check current task count (would need to parse active-tasks.md)
    # For now, return validation result
    can_interrupt_now = can_interrupt(agent_id, priority)
    
    return {
        "valid": can_interrupt_now or priority in ["P2", "P3"],
        "reason": "Agent in focus mode" if not can_interrupt_now and priority == "P0" else "OK",
        "should_queue": not can_interrupt_now and priority in ["P1", "P2", "P3"]
    }

def log_interrupt(agent_id: str, task_id: str, priority: str, reason: str):
    """Log interrupt event to state-log.md"""
    log_file = os.path.join(TASKS_DIR, "state-log.md")
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    
    entry = f"- {timestamp} | {task_id} | INTERRUPT | agent={agent_id} | priority={priority} | reason={reason}\n"
    
    with open(log_file, 'a') as f:
        f.write(entry)

def check_continuity(agents: List[str]) -> dict:
    """Check agent continuity and detect stalls"""
    continuity_config = load_config("continuity-guards")
    results = {}
    
    for agent_id in agents:
        state = get_agent_state(agent_id)
        # Would check last activity time here
        results[agent_id] = {
            "status": "ok",
            "mode": state.get("mode", "unknown"),
            "current_task": state.get("current_task")
        }
    
    return results

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: agent-scheduler.py <command> [args]")
        print("Commands:")
        print("  validate <agent_id> <priority>  - Validate task assignment")
        print("  interrupt <agent_id> <task_id> <priority> <reason> - Log interrupt")
        print("  continuity <agent_ids...>  - Check continuity")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "validate":
        if len(sys.argv) < 4:
            print("Usage: validate <agent_id> <priority>")
            sys.exit(1)
        result = validate_task_assignment(sys.argv[2], sys.argv[3])
        print(json.dumps(result, indent=2))
    
    elif command == "interrupt":
        if len(sys.argv) < 6:
            print("Usage: interrupt <agent_id> <task_id> <priority> <reason>")
            sys.exit(1)
        log_interrupt(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
        print(f"Interrupt logged for {sys.argv[2]} task {sys.argv[3]}")
    
    elif command == "continuity":
        if len(sys.argv) < 3:
            print("Usage: continuity <agent_ids...>")
            sys.exit(1)
        result = check_continuity(sys.argv[2:])
        print(json.dumps(result, indent=2))
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
