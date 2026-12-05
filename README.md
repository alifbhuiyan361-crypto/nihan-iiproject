# Nihan AI (निहान) — Personal Psychology & Voice Companion

A modular full-stack Python (FastAPI) AI companion featuring:
- **Deep Psychology Knowledge Base (`psychology_kb.py`)**: Emotion detection (Hindi, Bengali, English), CBT thought reframing, 4-7-8 breathing, 5-4-3-2-1 sensory grounding, and R.A.I.N. self-compassion.
- **Long-Term Memory & Background Monitoring (`memory_manager.py`)**: SQLite database storing Mind & Notes and automatic preference extraction controlled by a live status-bar toggle (`Monitoring: ON/OFF`).
- **Voice Profiles (`voice_config.py`)**: Curated Hindi, Bengali, and English voice profiles with pitch & rate controls.
- **Auto Cloud Update (`cloud_updater.py`)**: Optional Gemini Cloud API integration with automatic local fallback.

## Run Locally
```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 7860 --reload
```
Open `http://localhost:7860` in your browser.

## Free Website Hosting
1. **Render.com**: Create a free **Web Service**, connect your GitHub repo, set Build Command to `pip install -r requirements.txt` and Start Command to `uvicorn app:app --host 0.0.0.0 --port $PORT`.
2. **Hugging Face Spaces**: Go to the **Spaces** tab (`huggingface.co/spaces`), select **Docker** SDK, and upload these files.
