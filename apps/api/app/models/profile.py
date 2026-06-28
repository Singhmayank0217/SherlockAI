"""
app/models/profile.py
──────────────────────
ORM entity for a submitted profile.

Table: ``profiles``

Columns
-------
id          UUID v4 primary key
source_url  The raw URL / identifier submitted by the user
name        Resolved display name (null until pipeline completes)
title       Professional title (null until pipeline completes)
company     Employer (null until pipeline completes)
created_at  UTC creation timestamp
updated_at  UTC last-modification timestamp

Relationships
-------------
analyses    One-to-many → Analysis
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.analysis import Analysis


class Profile(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "profiles"

    source_url: Mapped[str] = mapped_column(
        Text, nullable=False, index=True
    )
    name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    title: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    company: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    analyses: Mapped[List["Analysis"]] = relationship(
        "Analysis",
        back_populates="profile",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<Profile id={self.id!r} source_url={self.source_url!r}>"