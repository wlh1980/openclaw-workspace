# CROSS_AGENT_SYNC_PROTOCOL.md

## Purpose
Prevent context fragmentation when HUBERT communicates directly with Bob/Benedict.

## Rule
Direct execution chats are allowed, but key outcomes must be synchronized back to Nova.

## Required Sync Packet (minimum)
1. Task name / objective
2. Final decision
3. Key files changed (paths)
4. Delivery artifacts (links/paths)
5. Risks / blockers
6. Next action owner

## Timing
- Sync immediately after a meaningful execution milestone
- Sync before ending the direct execution thread

## Rollout Safety Rule
Any bottom-layer architecture change must follow:
- gray/canary test first
- staged rollout second
- full rollout only after stable verification
