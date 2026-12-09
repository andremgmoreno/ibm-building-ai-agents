from __future__ import annotations

import re
from typing import Any
from urllib.parse import parse_qs, urlparse

import yt_dlp
from langchain_core.tools import tool
from youtube_transcript_api import YouTubeTranscriptApi


_VIDEO_ID_PATTERN = re.compile(r"^[A-Za-z0-9_-]{11}$")


def _youtube_dl_options(**options: Any) -> dict[str, Any]:
    return {"quiet": True, "no_warnings": True, **options}


@tool
def extract_video_id(url: str) -> str:
    """Extract the 11-character YouTube video ID from a URL or ID."""
    candidate = url.strip()
    if _VIDEO_ID_PATTERN.fullmatch(candidate):
        return candidate

    parsed_url = urlparse(candidate if "://" in candidate else f"https://{candidate}")
    host = parsed_url.netloc.lower().split(":", maxsplit=1)[0]
    parts = [part for part in parsed_url.path.split("/") if part]

    video_id = None
    if host in {"youtu.be", "www.youtu.be"} and parts:
        video_id = parts[0]
    elif host == "youtube.com" or host.endswith(".youtube.com"):
        if parsed_url.path == "/watch":
            video_id = parse_qs(parsed_url.query).get("v", [None])[0]
        elif len(parts) >= 2 and parts[0] in {"embed", "shorts", "live", "v"}:
            video_id = parts[1]

    if not video_id or not _VIDEO_ID_PATTERN.fullmatch(video_id):
        raise ValueError("Invalid YouTube URL or video ID.")
    return video_id


@tool
def fetch_transcript(video_id: str, language: str = "en") -> str:
    """Fetch and return a YouTube transcript in the requested language."""
    if not _VIDEO_ID_PATTERN.fullmatch(video_id):
        raise ValueError("video_id must be an 11-character YouTube video ID.")
    if not language.strip():
        raise ValueError("language must be a non-empty language code.")

    transcript = YouTubeTranscriptApi().fetch(video_id, languages=[language.strip()])
    return " ".join(snippet.text for snippet in transcript.snippets)


@tool
def search_youtube(query: str, max_results: int = 5) -> list[dict[str, str]]:
    """Search YouTube and return video titles, IDs, and URLs."""
    if not query.strip():
        raise ValueError("query must not be empty.")
    if not 1 <= max_results <= 25:
        raise ValueError("max_results must be between 1 and 25.")

    with yt_dlp.YoutubeDL(_youtube_dl_options(extract_flat=True)) as youtube_dl:
        result = youtube_dl.extract_info(
            f"ytsearch{max_results}:{query.strip()}",
            download=False,
        )

    return [
        {
            "title": entry.get("title") or "Untitled video",
            "video_id": entry["id"],
            "url": entry.get("url") or f"https://youtu.be/{entry['id']}",
        }
        for entry in result.get("entries", [])
        if entry and entry.get("id")
    ]


@tool
def get_full_metadata(url: str) -> dict[str, Any]:
    """Get title, views, duration, channel, likes, comments, and chapters."""
    with yt_dlp.YoutubeDL(_youtube_dl_options()) as youtube_dl:
        info = youtube_dl.extract_info(url, download=False)

    return {
        "title": info.get("title"),
        "views": info.get("view_count"),
        "duration": info.get("duration"),
        "channel": info.get("uploader"),
        "likes": info.get("like_count"),
        "comments": info.get("comment_count"),
        "chapters": info.get("chapters") or [],
    }


@tool
def get_trending_videos(region_code: str, max_results: int = 25) -> list[dict[str, Any]]:
    """Get trending YouTube videos for a two-letter region code."""
    region_code = region_code.strip().upper()
    if not re.fullmatch(r"[A-Z]{2}", region_code):
        raise ValueError("region_code must be a two-letter country code.")
    if not 1 <= max_results <= 25:
        raise ValueError("max_results must be between 1 and 25.")

    options = _youtube_dl_options(
        extract_flat=True,
        geo_bypass_country=region_code,
    )
    with yt_dlp.YoutubeDL(options) as youtube_dl:
        result = youtube_dl.extract_info(
            "https://www.youtube.com/feed/trending",
            download=False,
        )

    videos = []
    for entry in result.get("entries", []):
        if not entry:
            continue
        videos.append(
            {
                "title": entry.get("title"),
                "video_id": entry.get("id"),
                "url": entry.get("url"),
                "channel": entry.get("uploader"),
                "duration": entry.get("duration"),
                "view_count": entry.get("view_count"),
            }
        )
        if len(videos) == max_results:
            break
    return videos


@tool
def get_thumbnails(url: str) -> list[dict[str, Any]]:
    """Get available thumbnail URLs and resolutions for a YouTube video."""
    with yt_dlp.YoutubeDL(_youtube_dl_options()) as youtube_dl:
        info = youtube_dl.extract_info(url, download=False)

    thumbnails = []
    for thumbnail in info.get("thumbnails") or []:
        thumbnail_url = thumbnail.get("url")
        if not thumbnail_url:
            continue
        width = thumbnail.get("width")
        height = thumbnail.get("height")
        thumbnails.append(
            {
                "url": thumbnail_url,
                "width": width,
                "height": height,
                "resolution": f"{width or ''}x{height or ''}".strip("x"),
            }
        )
    return thumbnails


YOUTUBE_TOOLS = [
    extract_video_id,
    fetch_transcript,
    search_youtube,
    get_full_metadata,
    get_trending_videos,
    get_thumbnails,
]
TOOL_MAP = {youtube_tool.name: youtube_tool for youtube_tool in YOUTUBE_TOOLS}
