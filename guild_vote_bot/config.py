"""Application settings loaded from environment variables."""

from dataclasses import dataclass
import os

from dotenv import load_dotenv


@dataclass(frozen=True, slots=True)
class Settings:
    discord_token: str
    database_url: str


def load_settings() -> Settings:
    """Load required settings from the process environment and local .env file."""
    load_dotenv()

    discord_token = os.getenv("DISCORD_TOKEN", "").strip()
    database_url = os.getenv("DATABASE_URL", "").strip()

    missing = [
        name
        for name, value in (
            ("DISCORD_TOKEN", discord_token),
            ("DATABASE_URL", database_url),
        )
        if not value
    ]
    if missing:
        raise ValueError(f"Missing required environment variables: {', '.join(missing)}")

    if not database_url.startswith("postgresql+asyncpg://"):
        raise ValueError("DATABASE_URL must use the postgresql+asyncpg:// scheme")

    return Settings(discord_token=discord_token, database_url=database_url)
