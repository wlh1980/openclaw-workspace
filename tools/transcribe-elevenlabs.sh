#!/bin/bash
# ElevenLabs Speech-to-Text Transcription Script
# Usage: transcribe-elevenlabs.sh <audio_file>

set -e

API_KEY="sk_bccd951a8918dcdaa20f397d0322cba33e8cd8a39327b610"
AUDIO_FILE="$1"

if [ -z "$AUDIO_FILE" ]; then
    echo "Usage: $0 <audio_file>"
    exit 1
fi

if [ ! -f "$AUDIO_FILE" ]; then
    echo "Error: File not found: $AUDIO_FILE"
    exit 1
fi

echo "Transcribing: $AUDIO_FILE"

RESPONSE=$(curl -s -X POST "https://api.elevenlabs.io/v1/speech-to-text" \
    -H "xi-api-key: $API_KEY" \
    -F "file=@$AUDIO_FILE" \
    -F "model_id=scribe_v2" \
    -F "tag_audio_events=true")

# Extract text from JSON response
TEXT=$(echo "$RESPONSE" | grep -o '"text":"[^"]*"' | head -1 | sed 's/"text":"//;s/"$//')

if [ -n "$TEXT" ]; then
    echo "📝 TRANSCRIPTION:"
    echo "$TEXT"
else
    echo "Full response:"
    echo "$RESPONSE"
fi
