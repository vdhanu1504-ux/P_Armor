from fastapi import APIRouter
from app.api.v1.endpoints import auth, assets, telemetry, simulator, analytics, dashboard

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(assets.router)
api_router.include_router(telemetry.router)
api_router.include_router(simulator.router)
api_router.include_router(analytics.router)
api_router.include_router(dashboard.router)