from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List

app = FastAPI(title="AI Movie Studio API", version="0.3.0")

class Scene(BaseModel):
    scene: int = Field(ge=1)
    visual_prompt: str = ""
    narration: str = ""

class Project(BaseModel):
    prompt: str
    duration_minutes: int = Field(ge=1, le=3)
    style: str
    aspect_ratio: str
    voice: str
    script: str = ""
    scenes: List[Scene] = []

@app.get("/health")
def health():
    return {"ok": True, "service": "AI Movie Studio API", "generation_connected": False}

@app.post("/api/project/validate")
def validate_project(project: Project):
    return {
        "valid": True,
        "scene_count": len(project.scenes),
        "message": "Project structure valid. AI generation providers are not connected yet."
    }
