# MULTI_AGENT_COMMUNICATION_ENTRY_ARCHITECTURE.md

## Purpose
Reusable bottom-layer architecture for multi-agent communication entry design.
This document is intended for future OpenClaw deployments and can be reused across new environments.

## Goal
Prevent:
- duplicate replies
- agent identity confusion
- queue collision
- context pollution across roles
- unclear routing between specialist agents

## Recommended Agent Structure

### 1. Nova
- Role: main assistant / coordination / business / management
- Entry: primary communication channel

### 2. Bob
- Role: development / technical execution / debugging / automation
- Entry: isolated technical communication channel

### 3. Benedict
- Role: product learning / product analysis / PRD / restaurant SaaS understanding
- Entry: isolated product communication channel

## Core Principle
One agent should have one clear communication entry by default.
Do not rely on implicit identity detection inside one mixed chat when long-term stability matters.

## Recommended Architecture

### Preferred Model (Best Practice)
Use separate communication entries for each agent:
- Nova -> main private chat or main bot entry
- Bob -> dedicated technical chat / group / account binding
- Benedict -> dedicated product chat / group / account binding

### Acceptable Model
Use one platform (e.g. Telegram) with separate chats and explicit routing bindings:
- each chat_id maps to one default agent
- routing is based on stable identifiers, not display names

### Not Recommended
One shared chat where multiple agents are invoked informally by name.
This increases:
- duplicate risks
- routing ambiguity
- context confusion
- poor reproducibility

## Routing Rules
1. Bind routes by stable identifiers:
   - channel
   - account
   - chat_id / peer id
2. Avoid soft routing by display name only.
3. Avoid multi-agent sharing of one ambiguous session.
4. Keep specialist tasks out of the main assistant session when possible.

## Shared Knowledge Model
Agents may share knowledge files, but should not share ambiguous communication entry points.
Recommended shared layers:
- product knowledge
- management framework
- foundation routing rules
- toolchain notes

## Required Bottom-Layer Components
Every future reusable deployment should include:
- agent routing binding table
- communication entry naming convention
- duplicate-risk prevention rule
- health-check routine
- voice on/off rule
- file generation toolchain
- memory policy for role-specific and shared knowledge

## Reuse Guidance
When building a new environment:
1. define agent roles first
2. define communication entries second
3. bind stable routes third
4. validate duplicate-risk and isolation before heavy usage
5. then enable advanced features such as voice, file sending, and specialist automation

## Summary
The reusable bottom-layer model is:
- shared knowledge where useful
- isolated communication entries by role
- explicit routing by stable identifiers
- duplicate-risk handled as an architecture problem, not a user behavior problem
