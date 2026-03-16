#!/usr/bin/env python3
"""
Transcribe audio using Alibaba Cloud Fun-ASR (DashScope)
Usage: python3 transcribe-funasr.py <audio_file>
"""

import sys
import os
import json
import time
import base64
import requests

API_KEY = "sk-03452758a0794f6e8072b2754df4f50f"
# International endpoint (Singapore)
SUBMIT_URL = "https://dashscope-intl.aliyuncs.com/api/v1/services/audio/asr/transcription"
QUERY_URL = "https://dashscope-intl.aliyuncs.com/api/v1/tasks/{task_id}"

def upload_to_data_uri(file_path):
    """Convert local file to data URI for Fun-ASR"""
    with open(file_path, 'rb') as f:
        audio_data = base64.b64encode(f.read()).decode('utf-8')
    
    # Get file extension
    ext = os.path.splitext(file_path)[1].lower()
    mime_types = {
        '.ogg': 'audio/ogg',
        '.wav': 'audio/wav',
        '.mp3': 'audio/mpeg',
        '.m4a': 'audio/mp4',
        '.flac': 'audio/flac',
    }
    mime_type = mime_types.get(ext, 'audio/ogg')
    
    return f"data:{mime_type};base64,{audio_data}"

def submit_task(file_url):
    """Submit transcription task"""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "X-DashScope-Async": "enable",
    }
    
    data = {
        "model": "fun-asr",
        "input": {
            "file_urls": [file_url]
        },
        "parameters": {
            "channel_id": [0],
        },
    }
    
    response = requests.post(SUBMIT_URL, headers=headers, json=data)
    
    if response.status_code == 200:
        result = response.json()
        return result["output"]["task_id"]
    else:
        print(f"Submit failed: {response.status_code}")
        print(response.json())
        return None

def wait_for_result(task_id, timeout=60):
    """Poll for transcription result"""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        query_url = QUERY_URL.format(task_id=task_id)
        response = requests.post(query_url, headers=headers)
        
        if response.status_code == 200:
            result = response.json()
            status = result["output"]["task_status"]
            
            if status == "SUCCEEDED":
                # Get transcription result
                results = result["output"]["results"]
                if results and results[0].get("transcription_url"):
                    # Fetch transcription content
                    trans_url = results[0]["transcription_url"]
                    trans_response = requests.get(trans_url)
                    if trans_response.status_code == 200:
                        trans_data = trans_response.json()
                        # Extract text from transcripts
                        transcripts = trans_data.get("transcripts", [])
                        if transcripts:
                            text = transcripts[0].get("text", "")
                            return text
                return "Transcription completed but no text found"
            elif status == "FAILED":
                return f"Task failed: {result}"
            # PENDING or RUNNING - continue polling
            time.sleep(1)
        else:
            print(f"Query failed: {response.status_code}")
            print(response.json())
            time.sleep(1)
    
    return "Timeout waiting for transcription"

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 transcribe-funasr.py <audio_file>")
        sys.exit(1)
    
    audio_file = sys.argv[1]
    
    if not os.path.exists(audio_file):
        print(f"File not found: {audio_file}")
        sys.exit(1)
    
    print(f"Transcribing: {audio_file}")
    
    # Convert to data URI
    file_url = upload_to_data_uri(audio_file)
    print("File converted to data URI")
    
    # Submit task
    task_id = submit_task(file_url)
    if not task_id:
        sys.exit(1)
    
    print(f"Task ID: {task_id}")
    
    # Wait for result
    result = wait_for_result(task_id, timeout=120)
    print(f"\nTranscription Result:\n{result}")

if __name__ == "__main__":
    main()
