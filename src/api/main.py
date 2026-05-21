from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
from prometheus_fastapi_instrumentator import Instrumentator

from src.config import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title="E-commerce Recommender API",
        description="Système de recommandation personnalisé pour e-commerce avec analyse comportementale et LLM",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    Instrumentator().instrument(app).expose(app)
    
    from src.api.routers import events, recommendations, products
    
    app.include_router(events.router, prefix="/api/v1", tags=["events"])
    app.include_router(recommendations.router, prefix="/api/v1", tags=["recommendations"])
    app.include_router(products.router, prefix="/api/v1", tags=["products"])
    
    @app.get("/health")
    async def health_check():
        return {"status": "healthy", "environment": settings.environment}
    
    @app.on_event("startup")
    async def startup_event():
        logger.info("Starting E-commerce Recommender API")
        logger.info(f"Environment: {settings.environment}")
    
    @app.on_event("shutdown")
    async def shutdown_event():
        logger.info("Shutting down E-commerce Recommender API")
    
    return app


app = create_app()
