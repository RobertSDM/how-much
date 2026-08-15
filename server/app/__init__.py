from fastapi import FastAPI

from app.routes.health import health_route


def create_app() -> FastAPI:
    app = FastAPI(
        title="HowMuch",
        description="HowMuch is a price monitoring application",
        version="0.1.0",
    )

    app.include_router(health_route, tags=["health"])

    return app
