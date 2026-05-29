import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(ENV_FILE)


@dataclass(frozen=True, slots=True)
class Settings:
    bot_token: str
    admin_chat_id: int


def load_settings() -> Settings:
    token = os.getenv("BOT_TOKEN", "").strip()
    chat_id_raw = os.getenv("ADMIN_CHAT_ID", "").strip()

    if not token:
        if not ENV_FILE.is_file():
            raise ValueError(
                f"Создайте файл {ENV_FILE} (скопируйте .env.example) и укажите BOT_TOKEN"
            )
        raise ValueError(f"Укажите BOT_TOKEN в файле {ENV_FILE}")
    if not chat_id_raw:
        raise ValueError(
            f"Укажите ADMIN_CHAT_ID в файле {ENV_FILE} (ID закрытого чата администраторов)"
        )

    try:
        admin_chat_id = int(chat_id_raw)
    except ValueError as exc:
        raise ValueError("ADMIN_CHAT_ID должен быть целым числом") from exc

    return Settings(bot_token=token, admin_chat_id=admin_chat_id)
