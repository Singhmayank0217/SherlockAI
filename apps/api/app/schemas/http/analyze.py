from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field, field_validator


class AnalyzeRequest(BaseModel):
    input: str = Field(
        ...,
        min_length=3,
        max_length=2048,
        description="A public profile URL or uploaded file reference.",
        examples=["https://linkedin.com/in/example"],
    )

    @field_validator("input")
    @classmethod
    def strip_and_reject_blank(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("input must not be blank")
        return v

    model_config = {
        "json_schema_extra": {
            "examples": [{"input": "https://linkedin.com/in/example"}]
        }
    }


class ProfilePayload(BaseModel):
    name: Optional[str] = Field(None, examples=["John Doe"])
    title: Optional[str] = Field(None, examples=["Software Engineer"])
    company: Optional[str] = Field(None, examples=["Example Inc"])


class AnalyzeResponse(BaseModel):
    success: bool
    analysis_id: str = Field(..., examples=["3fa85f64-5717-4562-b3fc-2c963f66afa6"])
    status: str = Field(..., examples=["queued"])
    profile: ProfilePayload
    confidence: int = Field(..., ge=0, le=100, examples=[94])
    sources: List[str] = Field(default_factory=list, examples=[["LinkedIn", "GitHub"]])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "success": True,
                    "analysis_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
                    "status": "queued",
                    "profile": {
                        "name": "John Doe",
                        "title": "Software Engineer",
                        "company": "Example Inc",
                    },
                    "confidence": 94,
                    "sources": ["LinkedIn", "GitHub"],
                }
            ]
        }
    }


class ErrorDetail(BaseModel):
    code: int
    message: str


class ErrorResponse(BaseModel):
    success: bool = False
    error: ErrorDetail