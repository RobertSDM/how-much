from fastapi import APIRouter

health_route = APIRouter(prefix="/health", tags=["health"])


@health_route.get("", response_model=dict[str, str])
async def health():
    return {"status": "ok"}
