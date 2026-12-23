"""Discord bot application entry point."""

import discord
from discord.ext import commands

from discord_poll_bot.config import Settings
from discord_poll_bot.database import create_database


class PollBot(commands.Bot):
    """Bot instance with application database resources."""

    def __init__(self, settings: Settings) -> None:
        super().__init__(
            command_prefix=commands.when_mentioned,
            intents=discord.Intents.default(),
        )
        self.engine, self.session_factory = create_database(settings)

    async def close(self) -> None:
        await super().close()
        await self.engine.dispose()


async def run_bot(settings: Settings) -> None:
    bot = PollBot(settings)
    try:
        await bot.start(settings.discord_token)
    finally:
        await bot.close()
