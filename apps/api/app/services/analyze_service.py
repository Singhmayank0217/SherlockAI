from __future__ import annotations

import uuid
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import InvalidProfileInputError
from app.core.logging import get_logger
from app.schemas.domain.analysis import PipelineResult
from app.schemas.http.analyze import AnalyzeRequest, AnalyzeResponse, ProfilePayload

logger = get_logger(__name__)

_DOMAIN_SOURCE_MAP: dict[str, str] = {
    "linkedin.com": "LinkedIn",
    "github.com": "GitHub",
    "gitlab.com": "GitLab",
    "twitter.com": "X / Twitter",
    "x.com": "X / Twitter",
    "medium.com": "Medium",
    "dev.to": "DEV Community",
    "stackoverflow.com": "Stack Overflow",
}


class AnalyzeService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def analyze(self, request: AnalyzeRequest) -> AnalyzeResponse:
        logger.info("AnalyzeService.analyze | input=%s", request.input)

        self._validate_input(request.input)

        analysis_id = str(uuid.uuid4())
        result = await self._run_mock_pipeline(request.input)

        logger.info(
            "Analysis queued | analysis_id=%s confidence=%s sources=%s",
            analysis_id,
            result.confidence,
            result.sources,
        )

        return AnalyzeResponse(
            success=True,
            analysis_id=analysis_id,
            status="queued",
            profile=ProfilePayload(
                name=result.name,
                title=result.title,
                company=result.company,
            ),
            confidence=result.confidence,
            sources=result.sources,
        )

    def _validate_input(self, raw_input: str) -> None:
        lowered = raw_input.lower()
        known = any(domain in lowered for domain in _DOMAIN_SOURCE_MAP)
        if not known:
            logger.warning("Unrecognised profile source | input=%s", raw_input)

    async def _run_mock_pipeline(self, source_url: str) -> PipelineResult:
        sources = _infer_sources(source_url)
        logger.debug("_run_mock_pipeline | sources=%s", sources)
        return PipelineResult(
            name="John Doe",
            title="Software Engineer",
            company="Example Inc",
            confidence=94,
            sources=sources,
        )


def _infer_sources(url: str) -> List[str]:
    lowered = url.lower()
    found: List[str] = []

    for domain, label in _DOMAIN_SOURCE_MAP.items():
        if domain in lowered and label not in found:
            found.append(label)

    if "LinkedIn" in found and "GitHub" not in found:
        found.append("GitHub")

    return found or ["Web"]