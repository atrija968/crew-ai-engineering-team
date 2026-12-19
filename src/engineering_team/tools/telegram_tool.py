import os
from typing import Type

import requests
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class TelegramMessageInput(BaseModel):
    """Input schema for TelegramNotificationTool."""

    message: str = Field(
        ...,
        description="The plain-text or Markdown summary message to send via Telegram.",
    )


def send_telegram_notification(message: str) -> str:
    """Send a notification message using the Telegram Bot API."""
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not bot_token or not chat_id:
        return (
            "Telegram notification skipped: set TELEGRAM_BOT_TOKEN and "
            "TELEGRAM_CHAT_ID in your .env file to enable alerts."
        )

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message[:4000],  # Telegram message length limit is 4096 chars
    }

    try:
        response = requests.post(url, json=payload, timeout=15)
        response.raise_for_status()
        return "Telegram notification sent successfully."
    except requests.RequestException as exc:
        return f"Failed to send Telegram notification: {exc}"


class TelegramNotificationTool(BaseTool):
    name: str = "send_telegram_notification"
    description: str = (
        "Sends a concise status update or completion summary to the user's "
        "Telegram chat via the Telegram Bot API."
    )
    args_schema: Type[BaseModel] = TelegramMessageInput

    def _run(self, message: str) -> str:
        return send_telegram_notification(message)
