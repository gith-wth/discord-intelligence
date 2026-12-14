# Discord Intelligence

AI-powered Discord intelligence platform for Roblox communities.

## MVP 0.2

This scaffold includes a read-only Discord collector, SQLite storage, a local FastAPI search endpoint, explicit collection allowlists, and a separate historical-import command.

## Privacy and permissions

- Use this only in servers/channels where the server owner or administrators have explicitly authorized the bot and the collection.
- Give the bot only **View Channel** and **Read Message History** where needed. Do not grant Administrator, moderation, or message-sending permissions.
- Never use a personal Discord account token or self-bot. Use a bot token stored only in your local .env file.
- Enable the privileged **Message Content Intent** in the Discord Developer Portal only if Discord makes it available for your application.
- The collector fails closed: it stores nothing until at least one explicit allowlist ID is configured. For initial testing, configure both a server ID and specific channel IDs.
- Inform server members as appropriate, collect only what is needed, and define a retention/deletion policy before broader use.

## Configure from a local environment

1. Install Python 3.11+.
2. Install dependencies with pip install -r requirements.txt.
3. Copy .env.example to .env.
4. Add the bot token to .env; never commit .env.
5. Set DISCORD_ALLOWED_GUILD_IDS and DISCORD_ALLOWED_CHANNEL_IDS to comma-separated numeric IDs. Enable Developer Mode in Discord to copy IDs.
6. Run the live collector from backend/: python bot.py.
7. To import older messages from the explicitly allowed channels, stop the live collector and run python historical.py once. The bot needs permission to view those channels and read their message history. Discord's API and application settings may limit access.
8. In another terminal, run the API from backend/: uvicorn api:app --reload.

The collector and API must use the same working directory/database path. The API is currently intended for local development only; do not expose it publicly without authentication and transport security.

## Current endpoints

- GET /health
- GET /search?q=keyword&limit=20

## Next steps

1. Add authenticated local server/channel configuration and status views.
2. Add SQLite FTS5 search and result filters.
3. Add retention controls and deletion handling.
4. Add analysis agents only after ingestion and privacy controls are tested.
5. Add a dashboard and, later, an MCP interface.
