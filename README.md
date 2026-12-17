# AI Movie Studio V3 — Backend starter

This is a safe starter structure, not a deployed or fully working AI video service.

## Requirements
- Python 3.11+
- FastAPI
- uvicorn

Install:
    pip install fastapi uvicorn

Run locally:
    uvicorn main:app --host 0.0.0.0 --port 8000

## API
- GET /health
- POST /api/project/validate

## Next integration steps
1. Add a text-generation provider in `providers/story.py`.
2. Add Burmese TTS provider in `providers/tts.py`.
3. Add video/image generation provider in `providers/video.py`.
4. Add FFmpeg rendering worker.
5. Store API keys only as server environment variables, never in frontend files.

Provider modules are intentionally placeholders. No paid or free provider is silently selected.
