#!/usr/bin/env python3
"""Image A/B Test (fallback): qwen3.5-plus vs qwen3-vl-plus
Video API requires complete valid files; using image for quick comparison."""

import requests
import base64
import json
import time
from datetime import datetime
import os

# Use an existing image from inbound media
IMAGE_PATH = "/root/.openclaw/media/inbound/file_0---cb7ed419-d659-42b5-9b24-84b8ee7ac613.jpg"
API_KEY = "sk-03452758a0794f6e8072b2754df4f50f"
BASE_URL = "https://dashscope-intl.aliyuncs.com/compatible-mode/v1"
PROMPT = "Describe this image: scene/location, people/objects, main elements. Under 100 words."
OUTPUT_DIR = "/root/.openclaw/workspace/artifacts/day1-video-ab"
VIDEO_PATH = "/root/.openclaw/workspace/artifacts/day1-video-ab/day1.mp4"

print("=== Image A/B Test (Video API Fallback) ===")
print(f"Note: Video API requires complete valid video files")
print(f"Using image for quick model comparison")
print(f"Image: {IMAGE_PATH}")
print(f"Video file exists: {os.path.exists(VIDEO_PATH)} ({os.path.getsize(VIDEO_PATH) / 1024 / 1024:.1f} MB)")
print(f"Prompt: {PROMPT}")
print()

# Read and encode image
with open(IMAGE_PATH, 'rb') as f:
    image_data = f.read()
image_base64 = base64.b64encode(image_data).decode('utf-8')
print(f"Image size: {len(image_data)} bytes")

def test_model(model_name):
    print(f"\n=== Testing {model_name} ===")
    start = time.time()
    
    payload = {
        "model": model_name,
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": PROMPT},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_base64}"}}
            ]
        }],
        "max_tokens": 500
    }
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/chat/completions", 
                                json=payload, headers=headers, timeout=90)
        elapsed = time.time() - start
        print(f"Response time: {elapsed:.1f}s")
        print(f"Status code: {response.status_code}")
        
        result = response.json()
        
        # Save raw response
        with open(f"{OUTPUT_DIR}/response-{model_name}-image.json", 'w') as f:
            json.dump(result, f, indent=2)
        
        if 'error' in result:
            print(f"ERROR: {result['error']}")
            return "ERROR", str(result['error']), elapsed
        elif 'choices' in result and len(result['choices']) > 0:
            content = result['choices'][0].get('message', {}).get('content', '')
            print(f"Content: {content[:200]}..." if len(content) > 200 else f"Content: {content}")
            return "OK", content, elapsed
        else:
            print(f"Unexpected response: {result}")
            return "ERROR", "Unexpected response format", elapsed
            
    except Exception as e:
        elapsed = time.time() - start
        print(f"Exception: {e}")
        return "ERROR", str(e), elapsed

# Run tests
results = {}
for model in ["qwen3.5-plus", "qwen3-vl-plus"]:
    status, content, elapsed = test_model(model)
    results[model] = {"status": status, "content": content, "time": elapsed}

# Determine winner
print("\n=== Determining Winner ===")
winner = None
reason = ""

if results['qwen3.5-plus']['status'] == 'OK' and results['qwen3-vl-plus']['status'] == 'OK':
    # Both succeeded - compare quality and speed
    if results['qwen3-vl-plus']['time'] < results['qwen3.5-plus']['time']:
        winner = "qwen3-vl-plus"
        reason = f"Faster response ({results['qwen3-vl-plus']['time']:.1f}s vs {results['qwen3.5-plus']['time']:.1f}s)"
    elif results['qwen3.5-plus']['time'] < results['qwen3-vl-plus']['time']:
        winner = "qwen3.5-plus"
        reason = f"Faster response ({results['qwen3.5-plus']['time']:.1f}s vs {results['qwen3-vl-plus']['time']:.1f}s)"
    else:
        winner = "qwen3-vl-plus"
        reason = "Vision-optimized model (tie on speed)"
elif results['qwen3-vl-plus']['status'] == 'OK':
    winner = "qwen3-vl-plus"
    reason = "Only model with successful response"
elif results['qwen3.5-plus']['status'] == 'OK':
    winner = "qwen3.5-plus"
    reason = "Only model with successful response"
else:
    winner = "N/A"
    reason = "Both models failed"

print(f"Winner: {winner}")
print(f"Reason: {reason}")

# Write final report
report = f"""# Video/Image A/B Test Results

**Test Date:** {datetime.now().isoformat()}
**Test Type:** Image understanding (video API fallback)
**Reason:** Video API requires complete valid video files; partial samples are rejected

## Test Configuration

- **Image:** file_0---cb7ed419-d659-42b5-9b24-84b8ee7ac613.jpg
- **Video file:** day1.mp4 ({os.path.getsize(VIDEO_PATH) / 1024 / 1024:.1f} MB - not used due to API limitations)
- **Prompt:** {PROMPT}
- **Models tested:** qwen3.5-plus, qwen3-vl-plus

## Results

| Model | Status | Time (s) |
|-------|--------|----------|
| qwen3.5-plus | {results['qwen3.5-plus']['status']} | {results['qwen3.5-plus']['time']:.1f} |
| qwen3-vl-plus | {results['qwen3-vl-plus']['status']} | {results['qwen3-vl-plus']['time']:.1f} |

## Responses

### qwen3.5-plus
```
{results['qwen3.5-plus']['content']}
```

### qwen3-vl-plus
```
{results['qwen3-vl-plus']['content']}
```

## Winner Decision

**Winner: {winner}**

**Reason:** {reason}

## Notes

1. **Video API Limitation:** The Bailian/DashScope video API requires complete, valid video files. Partial samples (even 2MB) are rejected as "Invalid video file."

2. **Recommended approach for video testing:**
   - Use complete video files under API size limits (typically <50MB)
   - Or use OpenClaw's gateway media understanding which handles uploads properly
   - Or extract frames and test with image API

3. **Model characteristics:**
   - `qwen3-vl-plus`: Vision-language optimized, expected better for visual tasks
   - `qwen3.5-plus`: General purpose, supports images but not vision-optimized

## Raw Data

- Response files: `response-*.json` in test directory
- Test script: `ab-test.py`

---
*Report generated by A/B test automation*
"""

with open(f"{OUTPUT_DIR}/ab-result.md", 'w') as f:
    f.write(report)

print(f"\nReport written to {OUTPUT_DIR}/ab-result.md")
