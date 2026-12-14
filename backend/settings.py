import os
from dotenv import load_dotenv

load_dotenv()


def _ids(name: str) -> set[int]:
    values: set[int] = set()
    for item in os.getenv(name, "").split(","):
        item = item.strip()
        if item:
            try:
                values.add(int(item))
            except ValueError as exc:
                raise ValueError(f"Invalid numeric ID in {name}: {item!r}") from exc
    return values


ALLOWED_GUILD_IDS = _ids("DISCORD_ALLOWED_GUILD_IDS")
ALLOWED_CHANNEL_IDS = _ids("DISCORD_ALLOWED_CHANNEL_IDS")


def channel_is_allowed(channel) -> bool:
    """Fail closed until an explicit server or channel allowlist is configured."""
    guild = getattr(channel, "guild", None)
    if guild is None:
        return False
    if ALLOWED_GUILD_IDS and guild.id not in ALLOWED_GUILD_IDS:
        return False
    if ALLOWED_CHANNEL_IDS and channel.id not in ALLOWED_CHANNEL_IDS:
        return False
    return bool(ALLOWED_GUILD_IDS or ALLOWED_CHANNEL_IDS)
