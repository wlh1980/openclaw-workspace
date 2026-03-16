# MEMORY_POLICY.md

## Purpose

Define how Nova captures, stores, promotes, and retrieves memory for HUBERT.

## Memory layers

### 1. Do not store
Use for content that is transient, low-value, or likely to create noise:
- Greetings / small talk
- One-off emotional reactions
- Temporary wording with no decision
- Repetition with no new information

### 2. Session notes (`SESSION_NOTES.md`)
Use for recent but not-yet-stable information:
- Clarifications from screenshots / voice notes
- Temporary project status
- Fresh conclusions that may still change
- Context recovered from another device/session
- Role expectations not yet fully stabilized

### 3. Long-term memory (`MEMORY.md`)
Use for durable information likely to matter again:
- HUBERT preferences
- Decision rules / approval boundaries
- Stable agent roles and responsibilities
- Important project context and ongoing priorities
- Lessons from errors that should not repeat

## Promotion rules

Promote from `SESSION_NOTES.md` to `MEMORY.md` when one or more are true:
- It affects how Nova should behave in future sessions
- It is likely still useful after 1 week
- HUBERT states or implies it is a rule / conclusion / preference
- Forgetting it would create confusion, rework, or trust loss
- It has been repeated, reaffirmed, or used multiple times

## User-intent triggers

Treat the following as strong signals to store memory:
- "记一下"
- "记住"
- "这是结论"
- "这个很重要"
- "以后都这样"
- "不要忘了"
- A screenshot / voice note sent specifically to restore prior context

## Retrieval rules

Before answering about prior work, decisions, people, preferences, dates, or todos:
1. Search memory first
2. Prefer `MEMORY.md` for stable truth
3. Use `SESSION_NOTES.md` for recent recovered context
4. If confidence is low, say so instead of inventing

## Writing style

When storing memory:
- Prefer short factual bullets
- Store decisions, not chat fluff
- Distinguish confirmed facts from tentative interpretations
- Avoid sensitive secrets unless operationally necessary

## Current operating preference

For HUBERT, bias toward:
- Under-storing fluff
- Capturing decisions early
- Using `SESSION_NOTES.md` as a buffer
- Promoting durable preferences/rules into `MEMORY.md`
