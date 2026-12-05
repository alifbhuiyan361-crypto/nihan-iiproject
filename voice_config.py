"""
Nihan AI - Voice Profiles & Speech Configuration
Defines curated companion voice profiles for Hindi, Bengali, and English
with pitch, rate, and Web Speech API / TTS synthesis parameters.
"""

from typing import Dict, List


VOICE_PROFILES: Dict[str, Dict[str, object]] = {
    "nihan_warm_female": {
        "id": "nihan_warm_female",
        "name": "Nihan Warm Companion (Female)",
        "name_hi": "निहान स्नेही साथी (महिला)",
        "lang": "hi-IN",
        "pitch": 1.05,
        "rate": 0.96,
        "style": "Warm, empathetic, reassuring",
    },
    "nihan_calm_male": {
        "id": "nihan_calm_male",
        "name": "Nihan Calm Mentor (Male)",
        "name_hi": "निहान शांत मार्गदर्शक (पुरुष)",
        "lang": "hi-IN",
        "pitch": 0.88,
        "rate": 0.92,
        "style": "Deep, grounded, calming",
    },
    "nihan_bengali_friend": {
        "id": "nihan_bengali_friend",
        "name": "Nihan Bengali Companion",
        "name_hi": "निहान बांग्ला साथी",
        "lang": "bn-IN",
        "pitch": 1.02,
        "rate": 0.95,
        "style": "Gentle, friendly Bengali cadence",
    },
    "nihan_english_therapist": {
        "id": "nihan_english_therapist",
        "name": "Nihan Mindfulness Guide (English)",
        "name_hi": "निहान माइंडफुलनेस गाइड (अंग्रेज़ी)",
        "lang": "en-US",
        "pitch": 0.96,
        "rate": 0.90,
        "style": "Slow, soothing mindfulness voice",
    },
}


def list_voice_profiles() -> List[Dict[str, object]]:
    return list(VOICE_PROFILES.values())


def get_voice_profile(profile_id: str) -> Dict[str, object]:
    return VOICE_PROFILES.get(profile_id, VOICE_PROFILES["nihan_warm_female"])
