"""
Nihan AI - Deep Psychology Knowledge Base & Empathetic Companion Engine
Supports Hindi, Bengali, and English emotional cues, CBT techniques,
grounding exercises, and time-aware warm responses.
"""

from datetime import datetime
from typing import Dict, List, Optional, Tuple


EMOTION_LEXICON: Dict[str, Dict[str, List[str]]] = {
    "anxiety_stress": {
        "keywords": [
            "anxious", "anxiety", "stress", "stressed", "panic", "worried", "worry",
            "nervous", "overwhelmed", "tension", "scared", "fear", "overthinking",
            "चिंता", "टेंशन", "घबराहट", "डर", "तनाव", "परेशान", "बेचैन",
            "চিন্তা", "টেনশন", "ভয়", "উদ্বেগ", "অস্থির", "চাপ"
        ],
        "distortion": "Catastrophizing or Future-Tripping (imagining worst-case outcomes)",
        "technique_id": "grounding_54321",
    },
    "sadness_loneliness": {
        "keywords": [
            "sad", "lonely", "alone", "depressed", "cry", "crying", "hurt", "empty",
            "broken", "hopeless", "miss", "grief", "unhappy",
            "उदास", "अकेला", "अकेली", "दुखी", "रोना", "टूटा", "निराश", "खालीपन",
            "দুঃখ", "একা", "কষ্ট", "মন খারাপ", "কান্না", "হতাশ"
        ],
        "distortion": "Emotional Reasoning & Isolation Bias",
        "technique_id": "rain_self_compassion",
    },
    "anger_frustration": {
        "keywords": [
            "angry", "mad", "frustrated", "irritated", "annoyed", "hate", "furious",
            "unfair", "rage",
            "गुस्सा", "चिढ़", "नाराज", "खफा", "परेशान", "नफरत",
            "রাগ", "বিরক্ত", "ক্ষুব্ধ", "মেজাজ"
        ],
        "distortion": "Should-Statements or Personalization",
        "technique_id": "box_breathing",
    },
    "burnout_fatigue": {
        "keywords": [
            "tired", "exhausted", "burnout", "sleepy", "drained", "fatigue", "no energy",
            "थकान", "थका", "नींद", "कमजोर", "हार",
            "ক্লান্ত", "ঘুম", "অবসাদ", "শক্তি নেই"
        ],
        "distortion": "All-or-Nothing Productivity Pressure",
        "technique_id": "breathing_478",
    },
    "joy_gratitude": {
        "keywords": [
            "happy", "great", "awesome", "good", "excited", "grateful", "thankful",
            "love", "proud", "peace", "calm",
            "खुश", "अच्छा", "बढ़िया", "मजा", "धन्यवाद", "शांति", "गर्व",
            "খুশি", "ভালো", "দারুণ", "আনন্দ", "শান্তি", "ধন্যবাদ"
        ],
        "distortion": None,
        "technique_id": "gratitude_anchor",
    },
}


PSYCHOLOGY_TECHNIQUES: Dict[str, Dict[str, str]] = {
    "grounding_54321": {
        "title": "5-4-3-2-1 Sensory Grounding",
        "category": "Anxiety & Panic Relief (Somatic)",
        "steps": (
            "1. Notice 5 things you can SEE around you.\n"
            "2. Touch 4 things you can FEEL (chair, clothes, table).\n"
            "3. Listen for 3 things you can HEAR right now.\n"
            "4. Notice 2 things you can SMELL.\n"
            "5. Notice 1 thing you can TASTE or take one slow sip of water."
        ),
        "hi_summary": "5 चीज़ें देखें, 4 को छूकर महसूस करें, 3 आवाज़ें सुनें, 2 गंध पहचानें और 1 स्वाद पर ध्यान दें। इससे दिमाग तुरंत वर्तमान में आ जाता है।",
    },
    "breathing_478": {
        "title": "4-7-8 Nervous System Reset",
        "category": "Stress & Sleep Regulation",
        "steps": (
            "1. Inhale quietly through your nose for 4 seconds.\n"
            "2. Hold your breath gently for 7 seconds.\n"
            "3. Exhale slowly through your mouth for 8 seconds.\n"
            "Repeat 3–4 cycles to activate the parasympathetic vagus nerve."
        ),
        "hi_summary": "4 सेकंड नाक से सांस लें, 7 सेकंड रोकें और 8 सेकंड धीरे-धीरे मुंह से छोड़ें। यह आपके नर्वस सिस्टम को तुरंत शांत करता है।",
    },
    "box_breathing": {
        "title": "Box Breathing (4-4-4-4)",
        "category": "Emotional Regulation & Anger Cool-Down",
        "steps": (
            "1. Inhale for 4 seconds.\n"
            "2. Hold for 4 seconds.\n"
            "3. Exhale for 4 seconds.\n"
            "4. Hold empty for 4 seconds."
        ),
        "hi_summary": "4 सेकंड सांस लें, 4 सेकंड रोकें, 4 सेकंड छोड़ें और 4 सेकंड रुकें। गुस्से या झुंझलाहट को शांत करने का यह सबसे तेज़ तरीका है।",
    },
    "rain_self_compassion": {
        "title": "R.A.I.N. Mindfulness Method",
        "category": "Self-Compassion & Emotional Processing",
        "steps": (
            "R - Recognize what you are feeling without judgment.\n"
            "A - Allow the feeling to exist for a moment.\n"
            "I - Investigate gently: What does my heart need right now?\n"
            "N - Nurture yourself with kindness, as you would a close friend."
        ),
        "hi_summary": "R (पहचानें), A (स्वीकार करें), I (खुद से पूछें कि मन को क्या चाहिए), N (खुद के प्रति दयालु बनें जैसे आप अपने सबसे अच्छे दोस्त के साथ होते हैं)।",
    },
    "cbt_reframing": {
        "title": "CBT Thought Reframing",
        "category": "Cognitive Behavioral Therapy",
        "steps": (
            "1. Catch the automatic negative thought.\n"
            "2. Ask: What is the actual evidence for and against this thought?\n"
            "3. Replace extreme words ('always', 'never') with balanced reality."
        ),
        "hi_summary": "नकारात्मक विचार को पकड़ें, उसके पक्ष और विपक्ष में सबूत देखें, और 'हमेशा/कभी नहीं' जैसे शब्दों को संतुलित सोच से बदलें।",
    },
    "gratitude_anchor": {
        "title": "Positive Memory Anchoring",
        "category": "Positive Psychology",
        "steps": (
            "Pause for 15 seconds and savor what went well today. "
            "Naming positive moments trains the brain's reticular activating system "
            "to notice more resilience and joy."
        ),
        "hi_summary": "15 सेकंड रुककर आज की अच्छी बात को महसूस करें—इससे दिमाग सकारात्मक चीज़ों को ज़्यादा गहराई से याद रखता है।",
    },
}


def get_time_aware_greeting(language: str = "hi", hour: Optional[int] = None) -> str:
    """Return a warm, time-aware greeting in Hindi, Bengali, or English."""
    if hour is None:
        hour = datetime.now().hour

    if 5 <= hour < 12:
        period = "morning"
    elif 12 <= hour < 17:
        period = "afternoon"
    elif 17 <= hour < 22:
        period = "evening"
    else:
        period = "night"

    greetings = {
        "hi": {
            "morning": "सुप्रभात दोस्त! मैं निहान हूँ। आज की सुबह आपका मन कैसा महसूस कर रहा है?",
            "afternoon": "नमस्ते! दिन का समय अच्छा चल रहा है न? मैं निहान हूँ, बताइए आज क्या चल रहा है मन में?",
            "evening": "शुभ संध्या! पूरा दिन कैसा रहा? आप आराम से मुझसे सब कुछ साझा कर सकते हैं।",
            "night": "इतनी रात को जाग रहे हैं? मैं निहान हूँ—अगर कोई बात मन में चल रही है, तो मैं सुनने के लिए यहाँ हूँ।",
        },
        "bn": {
            "morning": "সুপ্রভাত বন্ধু! আমি নিহান। আজ সকালটা আপনার কেমন কাটছে?",
            "afternoon": "শুভ দুপুর! আমি নিহান। সারাদিনের ব্যস্ততার মাঝে আপনার মন এখন কেমন আছে?",
            "evening": "শুভ সন্ধ্যা! দিনটা কেমন গেল? মন খুলে আমার সাথে কথা বলতে পারেন।",
            "night": "এত রাতেও জেগে আছেন? আমি নিহান—মনে কোনো চিন্তা থাকলে নির্দ্বিধায় বলতে পারেন।",
        },
        "en": {
            "morning": "Good morning, friend! I'm Nihan. How is your mind feeling as you start the day?",
            "afternoon": "Good afternoon! I'm Nihan. How has your day been treating you so far?",
            "evening": "Good evening! I'm Nihan. Take a deep breath—how are you feeling after today?",
            "night": "Still awake late tonight? I'm Nihan, and I'm right here to listen whenever you want to talk.",
        },
    }
    lang_map = greetings.get(language, greetings["hi"])
    return lang_map[period]


def detect_emotion(text: str) -> Tuple[str, Optional[str], str]:
    """
    Analyze user text to detect primary emotional state,
    potential cognitive distortion, and recommended psychology technique.
    """
    lowered = text.lower()
    scores: Dict[str, int] = {}

    for emotion, data in EMOTION_LEXICON.items():
        count = sum(1 for kw in data["keywords"] if kw in lowered)
        if count > 0:
            scores[emotion] = count

    if not scores:
        return "neutral", None, "cbt_reframing"

    top_emotion = max(scores, key=scores.get)
    meta = EMOTION_LEXICON[top_emotion]
    return top_emotion, meta["distortion"], meta["technique_id"]


def build_empathetic_response(
    user_message: str,
    language: str = "hi",
    user_preferences: Optional[List[str]] = None,
) -> Dict[str, str]:
    """
    Generate a warm, psychologically grounded companion response
    when operating in local/offline fallback mode or augmenting cloud replies.
    """
    emotion, distortion, tech_id = detect_emotion(user_message)
    technique = PSYCHOLOGY_TECHNIQUES[tech_id]

    pref_note = ""
    if user_preferences:
        pref_note = f" (मुझे याद है कि आपको {user_preferences[0]} पसंद है।)" if language == "hi" else ""

    if emotion == "anxiety_stress":
        reply = (
            f"मैं समझ सकता हूँ कि इस वक्त मन में काफी बेचैनी या तनाव महसूस हो रहा है। "
            f"आप अकेले नहीं हैं—गहरी सांस लें।{pref_note}\n\n"
            f"🧠 **साइकोलॉजी सुझाव ({technique['title']}):**\n{technique['hi_summary']}\n\n"
            f"क्या आप बताना चाहेंगे कि किस खास बात से आपको सबसे ज़्यादा तनाव हो रहा है?"
        )
    elif emotion == "sadness_loneliness":
        reply = (
            f"आपकी बात सुनकर मुझे महसूस हो रहा है कि मन थोड़ा भारी या उदास है। "
            f"ऐसा महसूस होना बिल्कुल स्वाभाविक है, और मैं आपके साथ हूँ।{pref_note}\n\n"
            f"💛 **मन को संभालने का तरीका ({technique['title']}):**\n{technique['hi_summary']}\n\n"
            f"जब भी मन करे, बिना किसी झिझक के अपनी बात लिखें—मैं ध्यान से सुन रहा हूँ।"
        )
    elif emotion == "anger_frustration":
        reply = (
            f"गुस्सा या झुंझलाहट आना इस बात का संकेत है कि कोई सीमा या उम्मीद टूटी है। "
            f"पहले कुछ सेकंड रुककर खुद को शांत होने का मौका दें।{pref_note}\n\n"
            f"🌬️ **त्वरित तकनीक ({technique['title']}):**\n{technique['hi_summary']}\n\n"
            f"अगर आप चाहें तो मुझे बताएं कि क्या हुआ—हम मिलकर इसे शांत दिमाग से सुलझाएंगे।"
        )
    elif emotion == "burnout_fatigue":
        reply = (
            f"लगता है आप काफी थक चुके हैं। शरीर और दिमाग दोनों को आराम की ज़रूरत है—हर वक्त प्रोडक्टिव रहना ज़रूरी नहीं है।{pref_note}\n\n"
            f"🌿 **रिलैक्सेशन ({technique['title']}):**\n{technique['hi_summary']}\n\n"
            f"आज अपने लिए कम से कम 15 मिनट का शांत ब्रेक ज़रूर निकालें।"
        )
    elif emotion == "joy_gratitude":
        reply = (
            f"यह सुनकर बहुत अच्छा लगा! आपकी खुशी और सकारात्मक ऊर्जा महसूस हो रही है।{pref_note}\n\n"
            f"✨ **पॉजिटिव साइकोलॉजी ({technique['title']}):**\n{technique['hi_summary']}\n\n"
            f"इस अच्छे पल को मैं आपके 'मन और नोट्स' में याद रख सकता हूँ!"
        )
    else:
        reply = (
            f"मैं निहान हूँ, और आपकी बात ध्यान से सुन रहा हूँ।{pref_note} "
            f"आप अपने विचार, दिनचर्या, या मन की कोई भी उलझन मेरे साथ साझा कर सकते हैं।\n\n"
            f"💡 **टिप:** अगर आप चाहें तो ऊपर दिए गए **'निहान मॉनिटरिंग'** बटन से अपनी पसंद और नोट्स ऑटो-सेव रख सकते हैं, "
            f"या साइकोलॉजी टूलकिट से कोई अभ्यास चुन सकते हैं।"
        )

    return {
        "reply": reply,
        "detected_emotion": emotion,
        "cognitive_distortion": distortion or "None detected",
        "recommended_technique": technique["title"],
        "technique_steps": technique["steps"],
    }
