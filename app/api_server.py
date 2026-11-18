from fastapi import FastAPI

from app.config import get_settings
from app.routes import router

settings = get_settings()
app = FastAPI(title=settings.app_name, debug=settings.debug)
app.include_router(router)


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    return {"status": "ok"}
