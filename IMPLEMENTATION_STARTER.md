# Implementation Starter Notes — Smart Video Learning Tool (MVP)

This document contains starter tasks, a minimal API contract, UI wireframe, and simple prompt templates to help contributors implement the MVP quickly.

## Minimal API Contract

POST /api/process
- Input: { "url": "https://youtube.com/..", "quizType": "MCQ|SHORT" (optional) }
- Output (200):
  {
    "transcript": "...",
    "summary": "...",
    "key_points": ["...", "..."],
    "quiz": [ { "question": "...", "choices": ["A","B","C","D"]?, "answer": "...", "source_ts": "00:03:12" }, ... ]
  }
- Errors:
  - 400 invalid url
  - 404 transcript not found
  - 500 processing error

Notes:
- Ensure the API always returns exactly 10 quiz items in `quiz` on success.
- Transcript can be long; support chunking when sending to the LLM.

## Starter Tasks (priority order)

1. Transcript extraction PoC
   - Use `youtube-transcript-api` (python) or YouTube captions endpoints.
   - Endpoint: `POST /api/transcript` returns `{transcript, timestamps?}`.

2. LLM stubs
   - Implement local stubs that accept a transcript and return placeholder summary/key-points/quiz so UI can be developed without API keys.
   - Later replace stubs with real LLM calls (OpenAI or other).

3. Prompt templates
   - Summary prompt: "Summarize the following transcript in 5–8 sentences focusing on main concepts."
   - Key-points prompt: "List 6–12 concise key learning points from the transcript."
   - Quiz prompt: "Generate exactly 10 questions strictly based on this transcript. Provide multiple choice (4 choices) when possible, label correct answer."

4. Frontend wiring
   - `index.html` should include:
     - Input field for YouTube URL
     - Submit button
     - Sections: Summary, Key Points, Quiz
   - `script.js` responsibilities:
     - Validate URL
     - POST to `/api/process`
     - Render returned JSON into the UI with clear error handling

5. Tests
   - Unit test for transcript extraction using a sample video id.
   - Integration test: run API with stub LLM and verify JSON schema (transcript, summary, key_points, 10 quiz items).

## Simple Frontend Wireframe (HTML sketch)

- Header: app title and short description
- Form:
  - input[type=url] id="videoUrl"
  - button id="processBtn"
- Output area with 3 cards:
  - Summary (id="summary")
  - Key Points (id="keyPoints")
  - Quiz (id="quiz") — show question, choices, and an explanation area

## Chunking strategy for long transcripts
1. Split transcript into N-second windows or token-limited chunks.
2. Summarize each chunk individually.
3. Combine chunk summaries into a final summary (or ask LLM to synthesize).
4. For quiz generation, either generate per-chunk questions then select/merge, or feed combined context with careful prompting.

## Example stub `script.js` flow (for implementers)

1. On submit: read `#videoUrl` and validate.
2. Disable the button and show loading spinner.
3. POST to `/api/process` with JSON body.
4. On success: render `summary`, `key_points`, and `quiz`.
5. On error: display friendly message and re-enable controls.

## Helpful libraries and tools
- Backend: FastAPI + uvicorn (python), youtube-transcript-api
- HTTP client: `axios` or native fetch in frontend
- LLM: OpenAI Python client or direct HTTP to the LLM provider

## Developer notes & assumptions
- Start with English-only transcripts.
- Use stubs to avoid needing API keys initially.
- Keep UI and API contracts minimal and JSON-first for easy testing.

---

If you want, I can now scaffold a small FastAPI backend with a `/api/process` route that returns stubbed outputs, and connect it to the frontend `index.html`/`script.js` so you can test the full flow locally. Which should I do next?
