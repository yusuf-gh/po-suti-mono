import html
import logging
from zoneinfo import ZoneInfo

import httpx

from core import settings

logger = logging.getLogger(__name__)

TZ = ZoneInfo("Asia/Tashkent")


def format_request_message(obj) -> str:
    created = obj.created_at.astimezone(TZ).strftime("%d.%m.%Y %H:%M")
    description = html.escape(obj.description) if obj.description else "—"

    return (
        "🔔 <b>Новая заявка</b>\n"
        f"<code>#{str(obj.id)[:8]}</code>\n"
        "\n"
        f"👤 <b>Имя:</b> {html.escape(obj.name)}\n"
        f"📞 <b>Телефон:</b> {html.escape(obj.phone)}\n"
        f"💬 <b>Описание:</b> {description}\n"
        "\n"
        f"🕐 {created}"
    )


async def send_telegram(text: str) -> None:
    url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": settings.TELEGRAM_CHAT_ID,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.post(url, json=payload)
            resp.raise_for_status()
    except httpx.HTTPError:
        logger.exception("Не удалось отправить уведомление в Telegram")