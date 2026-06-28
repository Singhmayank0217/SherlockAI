from __future__ import annotations

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.http.analyze import AnalyzeRequest, AnalyzeResponse, ErrorResponse
from app.services.analyze_service import AnalyzeService

router = APIRouter(tags=["Analysis"])


def get_analyze_service(db: AsyncSession = Depends(get_db)) -> AnalyzeService:
    return AnalyzeService(db=db)


@router.post(
    "/analyze",
    response_model=AnalyzeResponse,
    status_code=status.HTTP_200_OK,
    summary="Analyse a public profile",
    description=(
        "Submit a public profile URL for AI-powered intelligence analysis.\n\n"
        "Returns a mocked analysis response with `status: queued`."
    ),
    responses={
        200: {"description": "Analysis queued successfully."},
        400: {"model": ErrorResponse, "description": "Invalid input."},
        422: {"model": ErrorResponse, "description": "Validation failed."},
        500: {"model": ErrorResponse, "description": "Internal server error."},
    },
)
async def analyze_profile(
    request: AnalyzeRequest,
    service: AnalyzeService = Depends(get_analyze_service),
) -> AnalyzeResponse:
    return await service.analyze(request)