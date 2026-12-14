import os
import discord
from dotenv import load_dotenv
from database import initialize, save_message, delete_message
from settings import channel_is_allowed

load_dotenv()
TOKEN = os.getenv("DISCORD_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("DISCORD_BOT_TOKEN is missing. Copy .env.example to .env and fill it in.")

intents = discord.Intents.default()
intents.guilds = True
intents.guild_messages = True
intents.message_content = True  # Enable this privileged intent in the Discord Developer Portal.

client = discord.Client(intents=intents)


@client.event
async def on_ready():
    initialize()
    print(f"Connected as {client.user}. Read-only collector is running.")
    print("Collection is fail-closed: only explicitly allowlisted servers/channels are processed.")


@client.event
async def on_message(message):
    if message.author.bot or not channel_is_allowed(message.channel):
        return
    save_message(message)


@client.event
async def on_message_edit(before, after):
    if not after.author.bot and channel_is_allowed(after.channel):
        save_message(after)


@client.event
async def on_message_delete(message):
    if channel_is_allowed(message.channel):
        delete_message(message.id)


if __name__ == "__main__":
    client.run(TOKEN)
