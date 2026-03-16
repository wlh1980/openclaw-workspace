# Bob1 A/B: coder-plus vs coder-next

## qwen3-coder-plus
- pass: 2/2
- avg latency: 2251.5 ms
  - two_sum: PASS (2377ms, http=200)
  - flatten: PASS (2126ms, http=200)

## qwen3-coder-next
- pass: 2/2
- avg latency: 3276.5 ms
  - two_sum: PASS (4713ms, http=200)
  - flatten: PASS (1840ms, http=200)

## Recommendation
- Recommended for Bob1 gray: **qwen3-coder-plus**