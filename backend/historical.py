import os
import discord
from dotenv import load_dotenv
from database import initialize, save_message
from settings import ALLOWED_CHANNEL_IDS, channel_is_allowed

load_dotenv()
TOKEN = os.getenv("DISCORD_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("DISCORD_BOT_TOKEN is missing; configure it in .env.")
if not ALLOWED_CHANNEL_IDS:
    raise RuntimeError("Set DISCORD_ALLOWED_CHANNEL_IDS to specific channel IDs before importing history.")

intents = discord.Intents.default()
intents.guilds = True
intents.guild_messages = True
intents.message_content = True
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    initialize()
    imported = 0
    try:
        for channel_id in sorted(ALLOWED_CHANNEL_IDS):
            channel = client.get_channel(channel_id)
            if channel is None:
                try:
                    channel = await client.fetch_channel(channel_id)
                except discord.HTTPException as exc:
                    print(f"Skipping channel {channel_id}: {exc}")
                    continue
            if not isinstance(channel, (discord.TextChannel, discord.Thread)):
                print(f"Skipping unsupported channel {channel_id}")
                continue
            if not channel_is_allowed(channel):
                print(f"Skipping channel {channel_id}: not in configured allowlists")
                continue
            print(f"Importing accessible history from #{getattr(channel, 'name', channel_id)}")
            try:
                async for message in channel.history(limit=None, oldest_first=True):
                    if message.author.bot or not message.content.strip():
                        continue
                    save_message(message)
                    imported += 1
            except discord.Forbidden:
                print(f"No permission to read history in channel {channel_id}")
            except discord.HTTPException as exc:
                print(f"Import interrupted for channel {channel_id}: {exc}")
        print(f"Historical import finished. Messages processed: {imported}")
    finally:
        await client.close()


if __name__ == "__main__":
    client.run(TOKEN)
