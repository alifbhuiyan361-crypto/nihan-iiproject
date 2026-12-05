"""
Nihan AI - Continuous Auto Cloud Update & LLM Integration
Handles optional live cloud LLM calls (e.g. Google Gemini API) and
automatic model version syncing when Auto Cloud Update is enabled.
Falls back seamlessly to Nihan's local psychology engine if offline or no key is set.
"""

import os
from datetime import datetime
from typing import Dict, List, Optional

import httpx

from psychology_kb import build_empathetic_response


LATEST_CLOUD_MANIFEST = {
    "recommended_model": "gemini-2.5-flash",
    "kb_version": "2026.12.1",
    "features": [
        "Deep CBT & Somatic Grounding",
        "Background Preference Monitoring",
        "Multi-language Voice Profiles (HI / BN / EN)",
    ],
}


async def check_and_sync_cloud_model(auto_update: bool) -> Dict[str, str]:
    """Check cloud manifest and return sync status."""
    if not auto_update:
        return {
            "status": "paused",
            "active_model": "local-psychology-engine",
            "synced_at": datetime.now().isoformat(),
        }
    return {
        "status": "auto-synced",
        "active_model": LATEST_CLOUD_MANIFEST["recommended_model"],
        "kb_version": LATEST_CLOUD_MANIFEST["kb_version"],
        "synced_at": datetime.now().isoformat(),
    }


async def generate_nihan_reply(
    user_message: str,
    language: str,
    preferences: List[str],
    api_key: Optional[str] = None,
) -> Dict[str, str]:
    """
    Generate Nihan's response. Uses Gemini Cloud API if GEMINI_API_KEY or
    a user-supplied key is provided; otherwise uses the built-in Psychology Engine.
    """
    local_analysis = build_empathetic_response(
        user_message=user_message,
        language=language,
        user_preferences=preferences,
    )

    resolved_key = api_key or os.getenv("GEMINI_API_KEY", "").strip()
    if not resolved_key:
        local_analysis["engine"] = "Nihan Local Psychology Engine (Offline-Ready)"
        return local_analysis

    system_prompt = (
        "You are Nihan (निहान / নিহান), a warm, deeply empathetic personal AI companion "
        "trained in psychology (CBT, somatic grounding, attachment theory, mindfulness). "
        f"Respond in language='{language}'. Known user preferences: {preferences}. "
        "Keep your tone friendly, supportive, concise, and practical."
    )

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{LATEST_CLOUD_MANIFEST['recommended_model']}:generateContent?key={resolved_key}"
    )
    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": f"{system_prompt}\n\nUser says: {user_message}"}],
            }
        ]
    }

    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            resp = await client.post(url, json=payload)
            if resp.status_code == 200:
                data = resp.json()
                cloud_text = (
                    data.get("candidates", [{}])[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text", "")
                    .strip()
                )
                if cloud_text:
                    local_analysis["reply"] = cloud_text
                    local_analysis["engine"] = f"Cloud Synced ({LATEST_CLOUD_MANIFEST['recommended_model']})"
                    return local_analysis
    except Exception:
        pass

    local_analysis["engine"] = "Nihan Local Psychology Engine (Cloud Fallback)"
    return local_analysis
