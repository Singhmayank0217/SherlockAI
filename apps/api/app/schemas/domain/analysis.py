from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field


class AnalysisDomain(BaseModel):
    id: str
    profile_id: str
    status: str
    confidence: Optional[int] = None
    sources: Optional[List[str]] = None

    model_config = {"from_attributes": True}


class PipelineResult(BaseModel):
    name: Optional[str] = None
    title: Optional[str] = None
    company: Optional[str] = None
    confidence: int = Field(..., ge=0, le=100)
    sources: List[str] = Field(default_factory=list)