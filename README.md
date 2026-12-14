# Discord Intelligence

AI-powered Discord intelligence platform for Roblox communities.

## MVP 0.1

This first scaffold contains a read-only Discord message collector, a local SQLite database, and a small FastAPI search endpoint.

### Safety and permissions

- Add the bot only to servers where you have permission from the server owner or administrators.
- Grant only **View Channels** and **Read Message History** where needed. Do not grant administrator, moderation, or message-sending permissions.
- Enable the privileged **Message Content Intent** in the Discord Developer Portal only if Discord makes it available for your application.
- Never use a personal Discord account token. Keep the bot token in a local `.env` file and never commit it.
- This starter collects message text from channels the bot can access. Tell server members/admins about the collection and configure retention before using it broadly.

### Run locally

1. Install Python 3.11+.
2. Install dependencies: `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and add your bot token.
4. From `backend/`, run the collector with `python bot.py`.
5. In another terminal, run the API with `uvicorn api:app --reload`.
6. Open `/docs` on the local API address to test the endpoints.

The collector and API must run in the same working directory so they use the same SQLite database. This is a development scaffold, not a hosted service.

## Next steps

1. Add server/channel allowlists and configurable retention.
2. Add historical import for channels the bot is authorized to read.
3. Add full-text search (SQLite FTS5).
4. Add analysis agents after the ingestion and privacy controls are tested.
5. Add a dashboard and, later, an MCP interface.
