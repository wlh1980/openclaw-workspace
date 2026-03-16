---
name: handoff-daily-report-automation
description: Standardize shift handoffs and daily report generation/archival with consistent templates and minimal missing context. Use when users ask for task handoff, shift transfer, hourly sync logging, daily summaries, end-of-day reports, or confirmation-before-archive workflows.
---

# Handoff Daily Report Automation

## Overview
Use this skill to make team communication auditable: every handoff and daily report follows one format and can be archived safely.

## Core Use Cases
1) Shift handoff between agents
2) Hourly team sync log entries
3) Daily summary generation before user confirmation
4) Archive after explicit confirmation

## Workflow

### Step 1) Capture handoff block
At shift boundary, record:
- current state
- completed work
- blockers
- first next action for successor

### Step 2) Generate hourly sync entry
For active tasks, add one hourly entry to shared log using standardized fields.

### Step 3) Generate daily summary draft
Create concise draft with:
- completed
- in-progress
- blockers/risks
- next actions

### Step 4) Confirmation-first archive
Send report first. Archive to final path only after confirmation.

## Standard Paths
- Hourly log: `bridge/HOURLY_SYNC_LOG.md`
- Daily summaries: `daily-summaries/YYYY-MM-DD.md`
- Index: `daily-summaries/INDEX.md`

## Automation Helper
Use `scripts/report_blocks.py` to generate consistent handoff/hourly/daily blocks.

## References
- Templates and required fields: `references/report-templates.md`
