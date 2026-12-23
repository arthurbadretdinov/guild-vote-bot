"""Run the Discord Poll Bot application."""

import asyncio

from discord_poll_bot.bot import run_bot
from discord_poll_bot.config import load_settings


def main() -> None:
    asyncio.run(run_bot(load_settings()))


if __name__ == "__main__":
    main()
