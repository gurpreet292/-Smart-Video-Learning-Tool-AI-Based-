"""LLM helper that uses OpenAI if `OPENAI_API_KEY` is set, otherwise falls back to deterministic stubs.

Functions:
- summarize(transcript)
- extract_key_points(transcript)
- generate_quiz(transcript)
"""
import os
from typing import List, Dict


def _use_openai() -> bool:
    return bool(os.environ.get("OPENAI_API_KEY"))


def summarize(transcript: str) -> str:
    if _use_openai():
        try:
            import openai
            openai.api_key = os.environ.get("OPENAI_API_KEY")
            prompt = (
                "You are an assistant that summarizes educational video transcripts. "
                "Produce a concise 5-8 sentence summary focusing on the main concepts and learning outcomes.\n\n"
                f"Transcript:\n{transcript}"
            )
            resp = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=400,
                temperature=0.3,
            )
            return resp["choices"][0]["message"]["content"].strip()
        except Exception:
            # fall through to stub
            pass

    # stub fallback
    return (
        "Stub summary: This is a synthesized summary generated from the provided transcript. "
        "Replace with LLM output in the real system."
    )


def extract_key_points(transcript: str, max_points: int = 8) -> List[str]:
    if _use_openai():
        try:
            import openai
            openai.api_key = os.environ.get("OPENAI_API_KEY")
            prompt = (
                "Extract a list of concise key learning points from the transcript. "
                "Return between 5 and {max_points} short bullets (plain text).\n\n"
                f"Transcript:\n{transcript}"
            )
            resp = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=300,
                temperature=0.2,
            )
            text = resp["choices"][0]["message"]["content"].strip()
            # simple split by newline and strip bullets
            lines = [l.strip().lstrip("-*").strip() for l in text.splitlines() if l.strip()]
            return lines[:max_points]
        except Exception:
            pass

    points = [f"Key point {i+1} (stub)" for i in range(min(max_points, 8))]
    return points


def generate_quiz(transcript: str, count: int = 10) -> List[Dict]:
    if _use_openai():
        try:
            import openai
            openai.api_key = os.environ.get("OPENAI_API_KEY")
            prompt = (
                "Generate exactly 10 clear quiz questions strictly based on the transcript. "
                "Prefer multiple-choice with 4 options and indicate the correct answer. "
                "Return JSON array of objects with fields: question, choices (array), answer (the correct choice text).\n\n"
                f"Transcript:\n{transcript}"
            )
            resp = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=800,
                temperature=0.6,
            )
            text = resp["choices"][0]["message"]["content"].strip()
            # Try to parse JSON from model output. If parsing fails, fall back to naive generation.
            import json
            try:
                parsed = json.loads(text)
                if isinstance(parsed, list):
                    return parsed[:count]
            except Exception:
                # not valid JSON; continue to fallback
                pass
        except Exception:
            pass

    # stub fallback
    quiz = []
    for i in range(count):
        quiz.append({
            "question": f"Stub question {i+1}: What is true?",
            "choices": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A",
            "explanation": "Stub explanation: derived from transcript.",
        })
    return quiz
