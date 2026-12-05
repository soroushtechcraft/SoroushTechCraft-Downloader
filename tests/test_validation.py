import pytest

from downloader.service import DownloadError, validate_url


@pytest.mark.parametrize(
    "url",
    [
        "https://www.youtube.com/watch?v=example",
        "https://youtu.be/example",
        "https://www.instagram.com/reel/example/",
        "https://www.tiktok.com/@creator/video/123",
        "https://www.likee.video/@creator/video/123",
        "https://pin.it/example",
        "https://soundcloud.com/artist/track",
        "https://www.linkedin.com/posts/example",
        "https://www.aparat.com/v/example",
    ],
)
def test_supported_platform_urls_are_accepted(url):
    assert validate_url(url) == url


@pytest.mark.parametrize(
    "url",
    ["file:///etc/passwd", "javascript:alert(1)", "https://example.com/video"],
)
def test_unsupported_or_unsafe_urls_are_rejected(url):
    with pytest.raises(DownloadError):
        validate_url(url)
