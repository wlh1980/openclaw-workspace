# Gray Identity Audit — 2026-03-14 23:53:38 UTC

- Config baseUrl: https://api.openai.com/v1
- Config api adapter: openai-responses
- Target model: gpt-5.3-codex

## 1) Network endpoint checks
- DNS resolved api.openai.com -> 162.159.140.245, 172.66.0.243
- TLS subject CN: api.openai.com
- TLS issuer CN: WE1

## 2) Provider API behavior checks
- GET /models/gpt-5.3-codex -> HTTP 200
- x-request-id present: yes (27927b57-6381-41cf...)
- model id returned: gpt-5.3-codex
- owned_by: system
- POST /responses (minimal probe) -> HTTP 200
- probe x-request-id: req_77660e0558a04b...
- probe response model: gpt-5.3-codex
- probe output (truncated): OPENAI_ID_OK

## 3) Conclusion
- Evidence is consistent with direct OpenAI endpoint/model execution.
- No indicator found that requests are being routed to Qwen/other backend under current config.
- Residual theoretical risk (provider-side hidden remap) cannot be 100% disproven from client side only.
