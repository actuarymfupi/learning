from fastapi import FastAPI

from backend.api.routes import router
from backend.core.config import Settings, get_settings
from backend.core.logging import configure_logging


def create_app(settings: Settings | None = None) -> FastAPI:
    """
    FastAPI application factory.
    """
    if settings is None:
        settings = get_settings()

    # Configure logging as early as possible
    configure_logging(settings)

    app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)

    # Routers
    app.include_router(router)

    return app
