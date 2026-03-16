---
name: product-learning-accelerator
description: Accelerate product/domain learning with a quality-preserving workflow, milestone checkpoints, and evidence-based progress tracking. Use when users ask to speed up product learning, estimate completion time, enforce hourly learning updates, compare current vs target mastery, or generate structured learning plans and checkpoints for agents like Benedict.
---

# Product Learning Accelerator

## Overview
Use this skill to turn vague “keep learning” requests into a measurable, fast, and quality-controlled learning pipeline.

## Workflow

### Step 1) Define learning scope and completion standard
Capture:
- scope modules (e.g., Help Manual / Video Tutorials / FAQ / Release Notes)
- target completion (e.g., 100%)
- quality constraints (no shallow summary, must include workflows/rules/edge cases)

Output:
- one-sentence completion definition
- module checklist

### Step 2) Baseline current progress
Use available evidence (notes, memory files, timestamps) to avoid fake progress.

Minimum evidence:
- latest artifact path
- latest timestamp
- current progress estimate with rationale

### Step 3) Build compressed timeline without sacrificing quality
Use phased plan:
- Phase A: knowledge mapping
- Phase B: deep module learning
- Phase C: scenario validation / PRD-level synthesis
- Buffer: gap fill

Each phase must include:
- duration
- outputs
- quality gate

### Step 4) Enforce checkpoint cadence
For active learning windows, require hourly checkpoints containing:
- timestamp
- progress %
- new learning outcomes
- blockers
- next-hour plan

Use `scripts/checkpoint.py` to generate consistent checkpoint blocks.

### Step 5) Escalate stalled learning
If no meaningful movement beyond the defined threshold (e.g., 120 minutes), mark as continuity risk and trigger escalation.

## Quality Gates
A phase is complete only if all pass:
1. Coverage gate: required modules covered
2. Depth gate: workflow + business rules + edge cases
3. Output gate: reusable artifact produced (not just chat text)

## References
- Checkpoint format and scoring rules: `references/learning-checkpoint-standard.md`
- Use script: `scripts/checkpoint.py`
