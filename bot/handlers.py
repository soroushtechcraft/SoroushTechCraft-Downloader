"""Telegram command and message handlers."""
from __future__ import annotations

import logging
from pathlib import Path

from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import ContextTypes

from downloader.service import DownloadError, download_media

logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "سلام! 👋\n"
        "لینک عمومی و مجاز از پلتفرم‌های پشتیبانی‌شده را بفرست تا بررسی و دانلود کنم.\n\n"
        "پلتفرم‌ها: Instagram، TikTok، Likee، Pinterest، SoundCloud، "
        "YouTube، LinkedIn و Aparat\n"
        "برای راهنما /help را بزن."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "راهنما:\n"
        "۱) لینک یک محتوای عمومی را ارسال کن.\n"
        "۲) تا پایان پردازش صبر کن.\n"
        "۳) فایل در صورت پشتیبانی و رعایت محدودیت حجم ارسال می‌شود.\n\n"
        "محتوای خصوصی، نیازمند ورود، DRM یا دارای محدودیت دسترسی پشتیبانی نمی‌شود. "
        "فقط محتوایی را دانلود کن که اجازه استفاده از آن را داری."
    )


async def handle_link(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    if message is None or not message.text:
        return
    settings = context.application.bot_data["settings"]
    status = await message.reply_text("⏳ لینک دریافت شد؛ در حال بررسی و پردازش…")
    media = None
    try:
        media = await download_media(
            message.text,
            Path(settings.download_dir),
            settings.max_file_size_mb,
        )
        await context.bot.send_chat_action(chat_id=message.chat_id, action=ChatAction.UPLOAD_DOCUMENT)
        with media.path.open("rb") as stream:
            await message.reply_document(
                document=stream,
                filename=media.path.name,
                caption=f"✅ {media.title[:700]}",
                read_timeout=120,
                write_timeout=120,
                connect_timeout=30,
            )
        await status.edit_text("✅ پردازش با موفقیت انجام شد.")
    except DownloadError as exc:
        await status.edit_text(f"❌ {exc}")
    except Exception:
        logger.exception("Unexpected Telegram handler failure")
        await status.edit_text("❌ هنگام ارسال فایل خطایی رخ داد. کمی بعد دوباره تلاش کن.")
    finally:
        if media is not None:
            media.path.unlink(missing_ok=True)
