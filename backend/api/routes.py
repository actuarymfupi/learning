from fastapi import APIRouter, Depends

from backend.core.config import Settings, get_settings
from backend.models.schemas import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["system"])  # noqa: D401
def health(settings: Settings = Depends(get_settings)) -> HealthResponse:
    """Health check endpoint."""
    return HealthResponse(app=settings.APP_NAME, version=settings.APP_VERSION, environment=settings.ENVIRONMENT)
