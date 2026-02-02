import logging
import os

from dotenv import load_dotenv

from henchman.entrypoints import ContextObject, cred_bot, help_msg, main_bot

load_dotenv()

LOGGER: logging.Logger = logging.getLogger("Bot")

CLIENT_ID: str = os.getenv("CLIENT_ID", "")
CLIENT_SECRET: str = os.getenv("CLIENT_SECRET", "")
BOT_ID = os.getenv("BOT_ID", "")
OWNER_ID = os.getenv("OWNER_ID", "")
CRED_LOGIN = os.getenv("CRED_LOGIN", "")

ctx_obj = ContextObject(
    logger=LOGGER,
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    bot_id=BOT_ID,
    owner_id=OWNER_ID,
    cred_login=CRED_LOGIN,
)


def main() -> None:
    main_bot(ctx_obj)


def credential_bot() -> None:
    cred_bot(ctx_obj)


def help() -> None:
    help_msg()


if __name__ == "__main__":
    main()
