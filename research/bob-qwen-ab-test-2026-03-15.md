# Bob model A/B gray test

- endpoint: https://dashscope-intl.aliyuncs.com/compatible-mode/v1/chat/completions
- tasks: two_sum, flatten_recursive

## qwen3.5-plus
- pass rate: 2/2
- avg latency: 65082.0 ms
  - two_sum: PASS (http=200, 65693 ms)
  - flatten_recursive: PASS (http=200, 64471 ms)

## qwen3-coder-plus
- pass rate: 2/2
- avg latency: 3359.0 ms
  - two_sum: PASS (http=200, 2839 ms)
  - flatten_recursive: PASS (http=200, 3879 ms)

## Recommendation for Bob
- Recommended primary for coding tasks: **qwen3-coder-plus**