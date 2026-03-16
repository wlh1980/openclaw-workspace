#!/usr/bin/env python3
"""Video A/B Test: qwen3.5-plus vs qwen3-vl-plus"""

import requests
import base64
import json
import time
from datetime import datetime

VIDEO_PATH = "/root/.openclaw/workspace/artifacts/day1-video-ab/day1.mp4"
API_KEY = "sk-03452758a0794f6e8072b2754df4f50f"
BASE_URL = "https://dashscope-intl.aliyuncs.com/compatible-mode/v1"
PROMPT = "Describe what you see in this video clip: scene/location, people/objects, main action. Under 100 words."
OUTPUT_DIR = "/root/.openclaw/workspace/artifacts/day1-video-ab"

print("=== Video A/B Test ===")
print(f"Video: {VIDEO_PATH}")
print(f"Prompt: {PROMPT}")
print()

# Read video sample (first 2MB - partial but may work for frame extraction by API)
print("Reading video sample...")
with open(VIDEO_PATH, 'rb') as f:
    video_data = f.read(2097152)  # 2MB sample

video_base64 = base64.b64encode(video_data).decode('utf-8')
print(f"Sample size: {len(video_data)} bytes, base64: {len(video_base64)} chars")

def test_model(model_name):
    print(f"\n=== Testing {model_name} ===")
    start = time.time()
    
    payload = {
        "model": model_name,
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": PROMPT},
                {"type": "video_url", "video_url": {"url": f"data:video/mp4;base64,{video_base64}"}}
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
        with open(f"{OUTPUT_DIR}/response-{model_name}.json", 'w') as f:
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

# Write summary
print("\n=== Summary ===")
for model, r in results.items():
    print(f"{model}: {r['status']} ({r['time']:.1f}s)")

summary = f"""# Video A/B Test Results

**Test Date:** {datetime.now().isoformat()}
**Video:** day1.mp4 (2MB sample from start)
**Prompt:** {PROMPT}

## Results

| Model | Status | Time (s) | Content |
|-------|--------|----------|---------|
| qwen3.5-plus | {results['qwen3.5-plus']['status']} | {results['qwen3.5-plus']['time']:.1f} | {results['qwen3.5-plus']['content'][:100]}... |
| qwen3-vl-plus | {results['qwen3-vl-plus']['status']} | {results['qwen3-vl-plus']['time']:.1f} | {results['qwen3-vl-plus']['content'][:100]}... |

## Detailed Responses

### qwen3.5-plus
- Status: {results['qwen3.5-plus']['status']}
- Time: {results['qwen3.5-plus']['time']:.1f}s
- Content: {results['qwen3.5-plus']['content']}

### qwen3-vl-plus
- Status: {results['qwen3-vl-plus']['status']}
- Time: {results['qwen3-vl-plus']['time']:.1f}s
- Content: {results['qwen3-vl-plus']['content']}

## Notes
- Used 2MB sample from start of video (full video is 250MB)
- Partial video may not be valid for API video understanding
- Raw responses saved to response-*.json files
"""

with open(f"{OUTPUT_DIR}/ab-result.md", 'w') as f:
    f.write(summary)

print(f"\nResults written to {OUTPUT_DIR}/ab-result.md")
