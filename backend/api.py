from fastapi import FastAPI, Query
from database import initialize, connect

app = FastAPI(title="Discord Intelligence API", version="0.1.0")


@app.on_event("startup")
def startup() -> None:
    initialize()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/search")
def search_messages(q: str = Query(min_length=2, max_length=300), limit: int = Query(default=20, ge=1, le=100)):
    pattern = f"%{q}%"
    with connect() as db:
        rows = db.execute("""
            SELECT guild_id, channel_id, channel_name, created_at, content, jump_url
            FROM messages
            WHERE content LIKE ?
            ORDER BY created_at DESC
            LIMIT ?
        """, (pattern, limit)).fetchall()
    return {"query": q, "count": len(rows), "results": [dict(row) for row in rows]}
