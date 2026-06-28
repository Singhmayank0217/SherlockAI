"""
app/models/analysis.py
──────────────────────
ORM entity for an intelligence analysis run.

Table: ``analyses``

Columns
-------
id           UUID v4 primary key
profile_id   FK → profiles.id (cascade delete)
status       Lifecycle: queued | processing | completed | failed
confidence   Integer 0–100 (null until completed)
sources      Comma-separated source labels (null until completed)
report_json  Full structured report as serialised JSON (null until completed)
created_at   UTC creation timestamp
updated_at   UTC last-modification timestamp
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.profile import Profile


class AnalysisStatus:
    """String constants for the analysis lifecycle state machine."""

    QUEUED = "queued"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class Analysis(Base, UUIDPrimaryKeyMixin, TimestampMixin):
    __tablename__ = "analyses"

    profile_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("profiles.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=AnalysisStatus.QUEUED,
    )

    confidence: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)

    sources: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    report_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    profile: Mapped["Profile"] = relationship(
        "Profile",
        back_populates="analyses",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return (
            f"<Analysis id={self.id!r} "
            f"profile_id={self.profile_id!r} "
            f"status={self.status!r}>"
        )