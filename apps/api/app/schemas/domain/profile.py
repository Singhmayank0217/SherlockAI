from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field


class ProfileDomain(BaseModel):
    id: str
    source_url: str
    name: Optional[str] = None
    title: Optional[str] = None
    company: Optional[str] = None

    model_config = {"from_attributes": True}


class CreateProfileCommand(BaseModel):
    source_url: str = Field(..., min_length=1, max_length=2048)