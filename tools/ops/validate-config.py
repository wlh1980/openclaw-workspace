#!/usr/bin/env python3
"""
Configuration Validator - Validates OpenClaw configuration for stability and security
"""

import json
import os
import sys

def load_json(path):
    with open(path, 'r') as f:
        return json.load(f)

def validate_openclaw_config():
    """Validate main OpenClaw configuration"""
    config_path = "/root/.openclaw/openclaw.json"
    issues = []
    warnings = []
    
    config = load_json(config_path)
    
    # Check channel policies
    channels = config.get("channels", {})
    
    # Feishu
    feishu = channels.get("feishu", {})
    if feishu.get("groupPolicy") == "open":
        issues.append("CRITICAL: channels.feishu.groupPolicy is 'open' - should be 'allowlist'")
    if feishu.get("dmPolicy") == "open":
        issues.append("CRITICAL: channels.feishu.dmPolicy is 'open' - should be 'pairing' or 'allowlist'")
    
    # Telegram
    telegram = channels.get("telegram", {})
    if telegram.get("dmPolicy") == "open":
        issues.append("CRITICAL: channels.telegram.dmPolicy is 'open' - should be 'pairing' or 'allowlist'")
    
    # Discord
    discord = channels.get("discord", {})
    if discord.get("groupPolicy") == "open":
        issues.append("CRITICAL: channels.discord.groupPolicy is 'open' - should be 'allowlist'")
    
    # WhatsApp
    whatsapp = channels.get("whatsapp", {})
    if whatsapp.get("groupPolicy") == "open":
        issues.append("CRITICAL: channels.whatsapp.groupPolicy is 'open' - should be 'allowlist'")
    
    # Check tools configuration
    tools = config.get("tools", {})
    elevated = tools.get("elevated", {})
    
    # If elevated tools enabled, ensure restrictive policies
    if elevated.get("enabled", False):
        for channel_name, channel_config in channels.items():
            if channel_config.get("groupPolicy") == "open":
                issues.append(f"CRITICAL: Elevated tools enabled with open groupPolicy on {channel_name}")
    
    return issues, warnings

def validate_scheduler_config():
    """Validate agent scheduler configuration"""
    config_dir = "/root/.openclaw/workspace/config"
    issues = []
    
    required_files = [
        "agent-scheduler.json",
        "task-priority-rules.json",
        "interrupt-protocol.json",
        "queue-policy.json",
        "continuity-guards.json"
    ]
    
    for filename in required_files:
        path = os.path.join(config_dir, filename)
        if not os.path.exists(path):
            issues.append(f"MISSING: Required config file {filename}")
        else:
            try:
                load_json(path)
            except json.JSONDecodeError as e:
                issues.append(f"INVALID JSON: {filename} - {e}")
    
    return issues

def validate_tts_consistency():
    """Check TTS configuration consistency"""
    main_config = load_json("/root/.openclaw/openclaw.json")
    settings_path = "/root/.openclaw/settings/tts.json"
    
    issues = []
    
    if os.path.exists(settings_path):
        settings = load_json(settings_path)
        main_tts = main_config.get("messages", {}).get("tts", {})
        
        settings_auto = settings.get("tts", {}).get("auto")
        main_auto = main_tts.get("auto")
        
        if settings_auto != main_auto:
            issues.append(f"TTS config mismatch: settings={settings_auto}, main={main_auto}")
    
    return issues

def main():
    print("=" * 60)
    print("OpenClaw Configuration Validator")
    print("=" * 60)
    
    all_issues = []
    all_warnings = []
    
    # Validate main config
    print("\n[1/4] Validating main OpenClaw configuration...")
    issues, warnings = validate_openclaw_config()
    all_issues.extend(issues)
    all_warnings.extend(warnings)
    print(f"  Found {len(issues)} issues, {len(warnings)} warnings")
    
    # Validate scheduler config
    print("\n[2/4] Validating agent scheduler configuration...")
    issues = validate_scheduler_config()
    all_issues.extend(issues)
    print(f"  Found {len(issues)} issues")
    
    # Validate TTS consistency
    print("\n[3/4] Validating TTS configuration consistency...")
    issues = validate_tts_consistency()
    all_issues.extend(issues)
    print(f"  Found {len(issues)} issues")
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    if all_issues:
        print(f"\n❌ CRITICAL ISSUES: {len(all_issues)}")
        for issue in all_issues:
            print(f"  - {issue}")
    else:
        print("\n✅ No critical issues found")
    
    if all_warnings:
        print(f"\n⚠️  WARNINGS: {len(all_warnings)}")
        for warning in all_warnings:
            print(f"  - {warning}")
    
    print("\n" + "=" * 60)
    
    return 0 if not all_issues else 1

if __name__ == "__main__":
    sys.exit(main())
