"""Transcript helper for the stub backend.

This module attempts to use `youtube_transcript_api` if available. If not installed,
it raises an informative RuntimeError so the developer can install dependencies.

It also includes a simple chunking helper for long transcripts.
"""
from typing import List, Tuple


def fetch_transcript(video_url: str) -> Tuple[str, List[Tuple[float, str]]]:
    """Fetch a transcript for a YouTube video URL.

    Returns:
      - full_transcript: str
      - timed: list of (start_seconds, text) tuples when available

    Raises RuntimeError with instructions if dependency isn't installed.
    """
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except Exception as e:
        raise RuntimeError(
            "youtube_transcript_api not installed. Install with: \n"
            "python3 -m pip install youtube-transcript-api"
        ) from e

    # extract video id from url (basic handling)
    video_id = None
    if 'v=' in video_url:
        # common full URL
        parts = video_url.split('v=')
        video_id = parts[1].split('&')[0]
    elif 'youtu.be/' in video_url:
        video_id = video_url.split('youtu.be/')[1].split('?')[0]
    else:
        # fallback: try last path segment
        video_id = video_url.rstrip('/').split('/')[-1]

    # fetch transcript (may raise an exception if not available)
    transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
    # transcript_list is list of {'text', 'start', 'duration'}
    timed = [(item['start'], item['text']) for item in transcript_list]
    full = ' '.join([t[1] for t in timed])
    return full, timed


def chunk_transcript(full_transcript: str, max_chars: int = 4000) -> List[str]:
    """Split the transcript into chunks not exceeding max_chars (simple by sentences).

    This is a naive chunker. For production, switch to token-based chunking.
    """
    import re
    sentences = re.split(r'(?<=[.!?])\s+', full_transcript)
    chunks = []
    cur = ''
    for s in sentences:
        if len(cur) + len(s) + 1 <= max_chars:
            cur = (cur + ' ' + s).strip()
        else:
            if cur:
                chunks.append(cur)
            cur = s
    if cur:
        chunks.append(cur)
    return chunks
