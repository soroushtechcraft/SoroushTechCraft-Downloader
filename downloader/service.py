"""Safe, size-limited media extraction powered by yt-dlp."""
from __future__ import annotations

import asyncio
import uuid
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

import yt_dlp

SUPPORTED_HOSTS = {
    "youtube.com", "youtu.be", "youtube-nocookie.com",
    "instagram.com", "tiktok.com", "likee.video", "likee.com",
    "pinterest.com", "pin.it", "soundcloud.com",
    "linkedin.com", "aparat.com",
}


class DownloadError(Exception):
    """Expected download or validation failure."""


@dataclass(frozen=True)
class DownloadedMedia:
    path: Path
    title: str
    webpage_url: str


def validate_url(url: str) -> str:
    """Accept only HTTP(S) links from supported public platforms."""
    value = url.strip()
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise DownloadError("لطفاً یک لینک معتبر با http یا https بفرست.")
    host = parsed.hostname.lower().removeprefix("www.")
    if not any(host == domain or host.endswith("." + domain) for domain in SUPPORTED_HOSTS):
        raise DownloadError("این پلتفرم هنوز در فهرست پلتفرم‌های پشتیبانی‌شده نیست.")
    return value


def _download_sync(url: str, output_dir: Path, max_bytes: int) -> DownloadedMedia:
    output_dir.mkdir(parents=True, exist_ok=True)
    job_id = uuid.uuid4().hex
    output_template = str(output_dir / f"{job_id}.%(ext)s")
    options = {
        "outtmpl": output_template,
        "format": f"best[filesize<={max_bytes}]/best",
        "max_filesize": max_bytes,
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "restrictfilenames": True,
        "overwrites": False,
        "socket_timeout": 20,
        "retries": 2,
    }
    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = Path(ydl.prepare_filename(info))
        if not filename.exists():
            matches = list(output_dir.glob(f"{job_id}.*"))
            if not matches:
                raise DownloadError("فایل خروجی پس از دانلود پیدا نشد.")
            filename = matches[0]
        if filename.stat().st_size > max_bytes:
            filename.unlink(missing_ok=True)
            raise DownloadError("حجم فایل از محدودیت تعیین‌شده بیشتر است.")
        return DownloadedMedia(
            path=filename,
            title=str(info.get("title") or "download"),
            webpage_url=str(info.get("webpage_url") or url),
        )
    except DownloadError:
        raise
    except yt_dlp.utils.DownloadError as exc:
        raise DownloadError("دانلود انجام نشد؛ ممکن است لینک خصوصی، حذف‌شده یا محدود باشد.") from exc
    except Exception as exc:
        raise DownloadError("در پردازش این لینک خطای غیرمنتظره‌ای رخ داد.") from exc


async def download_media(url: str, output_dir: Path, max_size_mb: int) -> DownloadedMedia:
    safe_url = validate_url(url)
    return await asyncio.to_thread(_download_sync, safe_url, output_dir, max_size_mb * 1024 * 1024)
