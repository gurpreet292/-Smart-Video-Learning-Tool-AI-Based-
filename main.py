from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from fastapi.middleware.cors import CORSMiddleware

from backend import transcript as transcript_helper
from backend import llm_stub


class ProcessRequest(BaseModel):
    url: HttpUrl
    quizType: str = "MCQ"


app = FastAPI(title="Smart Video Learning Tool - API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/api/process")
async def process(req: ProcessRequest):
    # Basic validation already done by Pydantic (HttpUrl)
    url = str(req.url)
    if 'youtube' not in url and 'youtu.be' not in url:
        raise HTTPException(status_code=400, detail="URL does not look like a YouTube link")

    # Try to fetch transcript; if transcript fetching isn't available or fails,
    # fall back to a short stub transcript so frontend can still function.
    try:
        full_transcript, timed = transcript_helper.fetch_transcript(url)
    except Exception as exc:
        # Log the issue (FastAPI stdout) and fall back
        print(f"transcript fetch failed: {exc}")
        full_transcript = (
            "This is a stub transcript for the provided video. In the final system, "
            "the transcript will be extracted from YouTube captions or a transcript API."
        )
        timed = []

    # Use LLM helper (will use OpenAI if OPENAI_API_KEY is set, otherwise returns stubs)
    summary = llm_stub.summarize(full_transcript)
    key_points = llm_stub.extract_key_points(full_transcript)
    quiz = llm_stub.generate_quiz(full_transcript, count=10)

    return {
        "transcript": full_transcript,
        "summary": summary,
        "key_points": key_points,
        "quiz": quiz,
    }
