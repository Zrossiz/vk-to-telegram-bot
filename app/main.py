from fastapi import FastAPI

app = FastAPI(title="vk-to-telegram-bot")

@app.get("/health")
async def health() -> dict[str, bool]:
    return {"ok": True}