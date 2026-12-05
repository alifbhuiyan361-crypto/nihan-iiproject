"""
Nihan AI - Main FastAPI Web Application
Run locally: uvicorn app:app --host 0.0.0.0 --port 7860 --reload
Deploy free on Hugging Face Spaces (Docker) or Render.com (Python Web Service).
"""

import os
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from cloud_updater import check_and_sync_cloud_model, generate_nihan_reply
from memory_manager import MemoryManager
from psychology_kb import PSYCHOLOGY_TECHNIQUES, get_time_aware_greeting
from voice_config import get_voice_profile, list_voice_profiles


BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app = FastAPI(title="Nihan Personal Psychology & Voice AI", version="2.0.0")
memory = MemoryManager()


class ChatRequest(BaseModel):
    message: str
    language: Optional[str] = None


class NoteRequest(BaseModel):
    title: str
    content: str
    mood: str = "neutral"


class SettingsUpdateRequest(BaseModel):
    monitoring_enabled: Optional[bool] = None
    auto_cloud_update: Optional[bool] = None
    preferred_language: Optional[str] = None
    voice_profile_id: Optional[str] = None
    verification_token: Optional[str] = None


@app.get("/", response_class=HTMLResponse)
async def home(request: Request) -> HTMLResponse:
    settings = memory.get_settings()
    greeting = get_time_aware_greeting(settings["preferred_language"])
    returne templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "greeting": greeting,
            "settings": settings,
            "voice_profiles": list_voice_profiles(),
            "techniques": PSYCHOLOGY_TECHNIQUES,
        },
    )


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "service": "Nihan AI"}


@app.get("/api/status")
async def get_status() -> dict:
    settings = memory.get_settings()
    voice = get_voice_profile(settings["voice_profile_id"])
    return {
        "settings": settings,
        "active_voice": voice,
        "preferences_count": len(memory.get_preferences()),
        "notes_count": len(memory.get_mind_notes()),
    }


@app.post("/api/toggle-monitoring")
async def toggle_monitoring() -> dict:
    settings = memory.get_settings()
    new_state = not settings["monitoring_enabled"]
    memory.update_setting("monitoring_enabled", "true" if new_state else "false")
    return {"monitoring_enabled": new_state}


@app.post("/api/chat")
async def chat(payload: ChatRequest) -> dict:
    settings = memory.get_settings()
    lang = payload.language or settings["preferred_language"]
    pref_texts = [p["preference_text"] for p in memory.get_preferences()[:5]]

    memory.log_message("user", payload.message)

    result = await generate_nihan_reply(
        user_message=payload.message,
        language=lang,
        preferences=pref_texts,
        api_key=settings.get("verification_token") or None,
    )

    memory.log_message("nihan", result["reply"], emotion=result["detected_emotion"])

    captured_pref = memory.background_extract_and_save(
        payload.message, result["detected_emotion"]
    )

    return {
        **result,
        "captured_preference": captured_pref,
        "monitoring_enabled": settings["monitoring_enabled"],
        "voice_profile": get_voice_profile(settings["voice_profile_id"]),
    }


@app.get("/api/notes")
async def get_notes() -> dict:
    return {
        "notes": memory.get_mind_notes(),
        "preferences": memory.get_preferences(),
    }


@app.post("/api/notes")
async def create_note(payload: NoteRequest) -> dict:
    note_id = memory.add_mind_note(payload.title, payload.content, payload.mood)
    return {"id": note_id, "status": "saved"}


@app.post("/api/settings")
async def update_settings(payload: SettingsUpdateRequest) -> dict:
    if payload.monitoring_enabled is not None:
        memory.update_setting(
            "monitoring_enabled", "true" if payload.monitoring_enabled else "false"
        )
    if payload.auto_cloud_update is not None:
        memory.update_setting(
            "auto_cloud_update", "true" if payload.auto_cloud_update else "false"
        )
    if payload.preferred_language is not None:
        memory.update_setting("preferred_language", payload.preferred_language)
    if payload.voice_profile_id is not None:
        memory.update_setting("voice_profile_id", payload.voice_profile_id)
    if payload.verification_token is not None:
        memory.update_setting("verification_token", payload.verification_token.strip())

    settings = memory.get_settings()
    sync_info = await check_and_sync_cloud_model(settings["auto_cloud_update"])
    return {"settings": settings, "cloud_sync": sync_info}


@app.post("/api/cloud-sync")
async def trigger_cloud_sync() -> dict:
    settings = memory.get_settings()
    sync_info = await check_and_sync_cloud_model(settings["auto_cloud_update"])
    memory.update_setting("last_cloud_sync", sync_info["synced_at"])
    return sync_info


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "7860"))
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=True)"""
Nihan AI - Main FastAPI Web Application
Run locally: uvicorn app:app --host 0.0.0.0 --port 7860 --reload
Deploy free on Hugging Face Spaces (Docker) or Render.com (Python Web Service).
"""

import os
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from cloud_updater import check_and_sync_cloud_model, generate_nihan_reply
from memory_manager import MemoryManager
from psychology_kb import PSYCHOLOGY_TECHNIQUES, get_time_aware_greeting
from voice_config import get_voice_profile, list_voice_profiles


BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app = FastAPI(title="Nihan Personal Psychology & Voice AI", version="2.0.0")
memory = MemoryManager()


class ChatRequest(BaseModel):
    message: str
    language: Optional[str] = None


class NoteRequest(BaseModel):
    title: str
    content: str
    mood: str = "neutral"


class SettingsUpdateRequest(BaseModel):
    monitoring_enabled: Optional[bool] = None
    auto_cloud_update: Optional[bool] = None
    preferred_language: Optional[str] = None
    voice_profile_id: Optional[str] = None
    verification_token: Optional[str] = None


@app.get("/", response_class=HTMLResponse)
async def home(request: Request) -> HTMLResponse:
    settings = memory.get_settings()
    greeting = get_time_aware_greeting(settings["preferred_language"])
    returne templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "greeting": greeting,
            "settings": settings,
            "voice_profiles": list_voice_profiles(),
            "techniques": PSYCHOLOGY_TECHNIQUES,
        },
    )


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "service": "Nihan AI"}


@app.get("/api/status")
async def get_status() -> dict:
    settings = memory.get_settings()
    voice = get_voice_profile(settings["voice_profile_id"])
    return {
        "settings": settings,
        "active_voice": voice,
        "preferences_count": len(memory.get_preferences()),
        "notes_count": len(memory.get_mind_notes()),
    }


@app.post("/api/toggle-monitoring")
async def toggle_monitoring() -> dict:
    settings = memory.get_settings()
    new_state = not settings["monitoring_enabled"]
    memory.update_setting("monitoring_enabled", "true" if new_state else "false")
    return {"monitoring_enabled": new_state}


@app.post("/api/chat")
async def chat(payload: ChatRequest) -> dict:
    settings = memory.get_settings()
    lang = payload.language or settings["preferred_language"]
    pref_texts = [p["preference_text"] for p in memory.get_preferences()[:5]]

    memory.log_message("user", payload.message)

    result = await generate_nihan_reply(
        user_message=payload.message,
        language=lang,
        preferences=pref_texts,
        api_key=settings.get("verification_token") or None,
    )

    memory.log_message("nihan", result["reply"], emotion=result["detected_emotion"])

    captured_pref = memory.background_extract_and_save(
        payload.message, result["detected_emotion"]
    )

    return {
        **result,
        "captured_preference": captured_pref,
        "monitoring_enabled": settings["monitoring_enabled"],
        "voice_profile": get_voice_profile(settings["voice_profile_id"]),
    }


@app.get("/api/notes")
async def get_notes() -> dict:
    return {
        "notes": memory.get_mind_notes(),
        "preferences": memory.get_preferences(),
    }


@app.post("/api/notes")
async def create_note(payload: NoteRequest) -> dict:
    note_id = memory.add_mind_note(payload.title, payload.content, payload.mood)
    return {"id": note_id, "status": "saved"}


@app.post("/api/settings")
async def update_settings(payload: SettingsUpdateRequest) -> dict:
    if payload.monitoring_enabled is not None:
        memory.update_setting(
            "monitoring_enabled", "true" if payload.monitoring_enabled else "false"
        )
    if payload.auto_cloud_update is not None:
        memory.update_setting(
            "auto_cloud_update", "true" if payload.auto_cloud_update else "false"
        )
    if payload.preferred_language is not None:
        memory.update_setting("preferred_language", payload.preferred_language)
    if payload.voice_profile_id is not None:
        memory.update_setting("voice_profile_id", payload.voice_profile_id)
    if payload.verification_token is not None:
        memory.update_setting("verification_token", payload.verification_token.strip())

    settings = memory.get_settings()
    sync_info = await check_and_sync_cloud_model(settings["auto_cloud_

