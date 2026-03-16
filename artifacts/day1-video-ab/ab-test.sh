#!/bin/bash
# Video A/B Test: qwen3.5-plus vs qwen3-vl-plus
# Using 500KB sample (to fit in request)

VIDEO_PATH="/root/.openclaw/workspace/artifacts/day1-video-ab/day1.mp4"
API_KEY="sk-03452758a0794f6e8072b2754df4f50f"
BASE_URL="https://dashscope-intl.aliyuncs.com/compatible-mode/v1"
PROMPT="Describe what you see in this video clip: scene/location, people/objects, main action. Under 100 words."
OUTPUT_DIR="/root/.openclaw/workspace/artifacts/day1-video-ab"

echo "=== Video A/B Test ==="
echo "Video: $VIDEO_PATH (500KB sample)"
echo "Prompt: $PROMPT"
echo ""

# Create 500KB sample and encode as base64
head -c 512000 "$VIDEO_PATH" | base64 -w 0 > /tmp/video_sample.b64
VIDEO_BASE64=$(cat /tmp/video_sample.b64)
SAMPLE_SIZE=$(wc -c < /tmp/video_sample.b64)
echo "Sample base64 size: $SAMPLE_SIZE bytes"

# Create JSON request body
create_request() {
  local MODEL=$1
  cat > /tmp/request.json << EOFJSON
{
  "model": "$MODEL",
  "messages": [
    {
      "role": "user",
      "content": [
        {"type": "text", "text": "$PROMPT"},
        {"type": "video_url", "video_url": {"url": "data:video/mp4;base64,$VIDEO_BASE64"}}
      ]
    }
  ],
  "max_tokens": 500
}
EOFJSON
}

# Test Model 1: qwen3.5-plus
echo ""
echo "=== Model 1: qwen3.5-plus ==="
create_request "qwen3.5-plus"
START1=$(date +%s)
curl -s --max-time 90 -X POST "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d @/tmp/request.json > /tmp/response1.json
END1=$(date +%s)
TIME1=$((END1 - START1))
echo "Response time: ${TIME1}s"
CONTENT1=$(jq -r '.choices[0].message.content // empty' /tmp/response1.json 2>/dev/null)
if [ -z "$CONTENT1" ]; then
  echo "ERROR or no content:"
  jq . /tmp/response1.json 2>/dev/null || cat /tmp/response1.json
  STATUS1="ERROR"
else
  echo "Content:"
  echo "$CONTENT1"
  STATUS1="OK"
fi
cp /tmp/response1.json "$OUTPUT_DIR/response-qwen3.5-plus.json"

# Test Model 2: qwen3-vl-plus  
echo ""
echo "=== Model 2: qwen3-vl-plus ==="
create_request "qwen3-vl-plus"
START2=$(date +%s)
curl -s --max-time 90 -X POST "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d @/tmp/request.json > /tmp/response2.json
END2=$(date +%s)
TIME2=$((END2 - START2))
echo "Response time: ${TIME2}s"
CONTENT2=$(jq -r '.choices[0].message.content // empty' /tmp/response2.json 2>/dev/null)
if [ -z "$CONTENT2" ]; then
  echo "ERROR or no content:"
  jq . /tmp/response2.json 2>/dev/null || cat /tmp/response2.json
  STATUS2="ERROR"
else
  echo "Content:"
  echo "$CONTENT2"
  STATUS2="OK"
fi
cp /tmp/response2.json "$OUTPUT_DIR/response-qwen3-vl-plus.json"

echo ""
echo "=== Summary ==="
echo "qwen3.5-plus: $STATUS1 (${TIME1}s)"
echo "qwen3-vl-plus: $STATUS2 (${TIME2}s)"

# Save summary
cat > "$OUTPUT_DIR/summary.txt" << EOF
Test Date: $(date -Iseconds)
Video: day1.mp4 (500KB sample from start)
Prompt: $PROMPT

qwen3.5-plus:
  Status: $STATUS1
  Time: ${TIME1}s
  Content: $CONTENT1

qwen3-vl-plus:
  Status: $STATUS2
  Time: ${TIME2}s
  Content: $CONTENT2
EOF

echo "Results saved to $OUTPUT_DIR"
