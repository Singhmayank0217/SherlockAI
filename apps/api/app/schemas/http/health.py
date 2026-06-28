"""
app/schemas/http/health.py
───────────────────────────
HTTP response model for GET /api/v1/health.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Response body for the health-check endpoint."""

    status: str = Field(..., examples=["ok"])
    service: str = Field(..., examples=["Sherlock AI API"])
    version: str = Field(..., examples=["1.0.0"])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "status": "ok",
                    "service": "Sherlock AI API",
                    "version": "1.0.0",
                }
            ]
        }
    }