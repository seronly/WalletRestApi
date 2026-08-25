from fastapi import FastAPI

from app.api.routers import wallet

app = FastAPI(
    title="Wallet REST API",
    version="1.0.0",
)

app.include_router(wallet.router)


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
