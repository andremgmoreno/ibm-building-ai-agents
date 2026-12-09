from types import SimpleNamespace
from unittest.mock import patch

import pytest

from youtube_tools import (
    extract_video_id,
    fetch_transcript,
    get_full_metadata,
    get_thumbnails,
    search_youtube,
)


@pytest.mark.parametrize(
    "url",
    [
        "https://www.youtube.com/watch?v=hfIUstzHs9A",
        "https://youtu.be/hfIUstzHs9A",
        "https://www.youtube.com/embed/hfIUstzHs9A",
        "https://www.youtube.com/shorts/hfIUstzHs9A",
        "hfIUstzHs9A",
    ],
)
def test_extract_video_id_accepts_common_url_formats(url: str) -> None:
    assert extract_video_id.invoke({"url": url}) == "hfIUstzHs9A"


def test_extract_video_id_rejects_invalid_url() -> None:
    with pytest.raises(ValueError, match="Invalid YouTube URL"):
        extract_video_id.invoke({"url": "https://example.com/video"})


def test_fetch_transcript_joins_snippet_text() -> None:
    with patch("youtube_tools.YouTubeTranscriptApi") as transcript_api:
        transcript_api.return_value.fetch.return_value.snippets = [
            SimpleNamespace(text="Hello"),
            SimpleNamespace(text="world"),
        ]

        result = fetch_transcript.invoke({"video_id": "hfIUstzHs9A", "language": "en"})

    assert result == "Hello world"
    transcript_api.return_value.fetch.assert_called_once_with(
        "hfIUstzHs9A", languages=["en"]
    )


def test_search_youtube_formats_results_without_network() -> None:
    with patch("youtube_tools.yt_dlp.YoutubeDL") as youtube_dl_class:
        youtube_dl = youtube_dl_class.return_value.__enter__.return_value
        youtube_dl.extract_info.return_value = {
            "entries": [{"id": "hfIUstzHs9A", "title": "Example"}]
        }

        result = search_youtube.invoke({"query": "example", "max_results": 1})

    assert result == [
        {
            "title": "Example",
            "video_id": "hfIUstzHs9A",
            "url": "https://youtu.be/hfIUstzHs9A",
        }
    ]


def test_metadata_tool_returns_requested_fields_without_network() -> None:
    with patch("youtube_tools.yt_dlp.YoutubeDL") as youtube_dl_class:
        youtube_dl = youtube_dl_class.return_value.__enter__.return_value
        youtube_dl.extract_info.return_value = {
            "title": "Example",
            "view_count": 12,
            "chapters": None,
        }

        result = get_full_metadata.invoke({"url": "https://youtu.be/hfIUstzHs9A"})

    assert result["title"] == "Example"
    assert result["views"] == 12
    assert result["chapters"] == []


def test_thumbnail_tool_formats_resolutions_without_network() -> None:
    with patch("youtube_tools.yt_dlp.YoutubeDL") as youtube_dl_class:
        youtube_dl = youtube_dl_class.return_value.__enter__.return_value
        youtube_dl.extract_info.return_value = {
            "thumbnails": [
                {"url": "https://example.com/thumb.jpg", "width": 640, "height": 360}
            ]
        }

        result = get_thumbnails.invoke({"url": "https://youtu.be/hfIUstzHs9A"})

    assert result == [
        {
            "url": "https://example.com/thumb.jpg",
            "width": 640,
            "height": 360,
            "resolution": "640x360",
        }
    ]
