import os
import discord
from dotenv import load_dotenv
from database import initialize, save_message, delete_message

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


@client.event
async def on_message(message):
    if message.author.bot:
        return
    save_message(message)


@client.event
async def on_message_edit(before, after):
    if not after.author.bot:
        save_message(after)


@client.event
async def on_message_delete(message):
    delete_message(message.id)


if __name__ == "__main__":
    client.run(TOKEN)
