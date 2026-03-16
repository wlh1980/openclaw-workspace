# FOUNDATION_ROUTING_RULES.md

## Purpose
Reusable bottom-layer routing and session-control rules for multi-agent OpenClaw setups.

## Key Risk
When the same human talks to multiple agents through different Telegram accounts, windows, or chats, duplicate replies, routing ambiguity, and queue confusion can happen.

## Permanent Rules
1. One agent should have one clearly defined communication entry by default.
2. Main agent (Nova), Builder (Bob), and Product agent (Benedict) should not share ambiguous routing paths.
3. Different Telegram accounts / chats should use explicit routing or binding rules whenever possible.
4. Avoid mixing multiple agent identities inside one unclear chat path.
5. For future multi-agent deployments, build clear channel-to-agent mapping first before heavy usage.
6. When possible, use distinct chats / accounts / bindings for Nova, Bob, and Benedict.
7. High-context work and long-running specialist tasks should be separated from the main assistant session.
8. Duplicate-reply risk should be treated as a core architecture concern in reusable deployments.

## Recommended Baseline Setup
- Nova: main communication channel
- Bob: separate technical execution channel or explicit binding
- Benedict: separate product-learning/product-analysis channel or explicit binding
- Shared knowledge files, but separated chat entry points

## Future Architecture Goal
The bottom-layer reusable setup should include:
- explicit routing rules
- session isolation
- duplicate-risk control
- health-check logic
- document generation toolchain
- voice on/off control rules
