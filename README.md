# SoroushTechCraft Downloader

[![English](https://img.shields.io/badge/English-EN-1f6feb?style=for-the-badge)](README.md) [![فارسی](https://img.shields.io/badge/فارسی-FA-00a86b?style=for-the-badge)](README.fa.md) [![Русский](https://img.shields.io/badge/Русский-RU-dc3545?style=for-the-badge)](README.ru.md)


Downloader is a Telegram bot for fetching **publicly accessible media** from supported platforms. It is written in Python and uses yt-dlp for extraction.

> This is an independent project. It is not affiliated with Instagram, TikTok, YouTube, LinkedIn, Pinterest, SoundCloud, Likee, or Aparat.

## Current status

**Early MVP / foundation.** The Telegram bot, URL validation, size-limited extraction service, basic tests, and GitHub Actions workflow are in place. Actual extractor availability varies by platform and can change over time; each platform needs real-world integration testing before being described as fully supported.

## Features

- Telegram commands: `/start` and `/help`
- URL host validation and HTTP(S)-only links
- yt-dlp extraction in a worker thread
- Download size limit (default: 45 MB)
- Temporary-file cleanup after sending
- Environment-based secret configuration
- Automated syntax and unit tests on GitHub Actions

## Platforms targeted

YouTube, Instagram, TikTok, Likee, Pinterest, SoundCloud, LinkedIn, and Aparat. Support depends on public content availability and the current yt-dlp extractor. Private, login-gated, DRM-protected, or otherwise access-restricted content is not supported.

## Requirements

- Python 3.10+
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- Internet access to Telegram and the target platform

## Setup

### 1. Clone and install

```bash
git clone https://github.com/soroushtechcraft/SoroushTechCraft-Downloader.git
cd SoroushTechCraft-Downloader
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 2. Configure secrets

Copy `.env.example` to `.env` and set your token. Never commit `.env` or publish your bot token.

```env
TELEGRAM_BOT_TOKEN=replace_with_your_bot_token
MAX_FILE_SIZE_MB=45
DOWNLOAD_DIR=downloads
LOG_LEVEL=INFO
```

### 3. Run

```bash
python main.py
```

## Run tests

```bash
pip install pytest
pytest -q
python -m compileall -q .
```

## Configuration

| Variable | Default | Description |
|---|---:|---|
| `TELEGRAM_BOT_TOKEN` | required | Token from BotFather |
| `MAX_FILE_SIZE_MB` | `45` | Maximum downloaded file size (1–49 MB) |
| `DOWNLOAD_DIR` | `downloads` | Temporary download directory |
| `LOG_LEVEL` | `INFO` | Python logging level |

## Responsible use

Use this bot only for content you own or are authorized to download. Respect copyright, platform terms, privacy, and local law. The project does not attempt to bypass DRM, paywalls, login requirements, private-account controls, or other access restrictions. Do not redistribute content without permission.

## Limitations and roadmap

- Platform extractors must be tested individually against current public URLs.
- Telegram's hosted Bot API imposes file-size and timeout constraints; the configured limit intentionally leaves a margin.
- Production deployment should add per-user rate limits, concurrency controls, queueing, metrics, and abuse prevention.
- Add integration tests using creator-owned or explicitly licensed sample media.

## License

MIT. See [LICENSE](LICENSE).
