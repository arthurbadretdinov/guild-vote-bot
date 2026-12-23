"""Run the Guild Vote Bot application."""

import asyncio

from guild_vote_bot.bot import run_bot
from guild_vote_bot.config import load_settings


def main() -> None:
    asyncio.run(run_bot(load_settings()))


if __name__ == "__main__":
    main()
