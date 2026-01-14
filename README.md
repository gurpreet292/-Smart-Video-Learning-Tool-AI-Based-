# Smart Video Learning Tool – AI-Based Educational Assistant

This workspace contains a small prototype and project planning for the Smart Video Learning Tool — an AI system that converts educational YouTube videos into summaries, key points, and 10 quiz questions.

Primary files
- `PROJECT_BRIEF.md` — full project brief, technical contract, roadmap, and next steps.
- `index.html`, `style.css`, `script.js` — simple frontend placeholders (currently empty).

Getting started (quick)
1. Read the project brief:
   - Open `PROJECT_BRIEF.md` for objectives, design, and the MVP roadmap.

2. Run a static preview of the frontend (optional):

```bash
# from project root
python3 -m http.server 8000
# then open http://localhost:8000 in your browser
# Smart Video Learning Tool – AI-Based Educational Assistant

This workspace contains a small prototype and project planning for the Smart Video Learning Tool — an AI system that converts educational YouTube videos into summaries, key points, and 10 quiz questions.

Primary files
- `PROJECT_BRIEF.md` — full project brief, technical contract, roadmap, and next steps.
- `index.html`, `style.css`, `script.js` — simple frontend UI and client-side stub.
- `backend/` — scaffolded FastAPI stub and helper modules.

Getting started (quick)
1. Read the project brief:
   - Open `PROJECT_BRIEF.md` for objectives, design, and the MVP roadmap.

2. Run a static preview of the frontend (optional):

```bash
# from project root
python3 -m http.server 8000
# then open http://localhost:8000 in your browser
```

Backend scaffold (stub)
-----------------------
A stub backend is provided under `backend/` to help develop the frontend and provide a clear API contract.

To run the stub locally:

```bash
# (if pip is missing, on Ubuntu/Debian you can install it)
sudo apt update && sudo apt install -y python3-pip

# install dependencies into your user site-packages:
python3 -m pip install --user -r requirements.txt

# make the helper script executable and run it, or run uvicorn directly:
chmod +x start_backend.sh
./start_backend.sh

# (alternative) Run uvicorn directly:
# python3 -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

Notes
- The backend stub uses `youtube-transcript-api` only if you call the transcript helper; install it separately when needed.
- If you cannot or prefer not to run the backend, the frontend will automatically fall back to a client-side stub so you can test the UI immediately.

Next recommended actions
- Implement real transcript extraction and replace the LLM stubs with actual API calls (OpenAI or another provider).
- Add unit/integration tests for transcript extraction and the API contract.

If you'd like, I can continue by implementing transcript extraction and LLM prompt wiring next.
