from __future__ import annotations

from typing import Any


class SherlockError(Exception):
    message: str = "An unexpected error occurred."

    def __init__(self, message: str | None = None, **context: Any) -> None:
        self.message = message or self.__class__.message
        self.context = context
        super().__init__(self.message)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(message={self.message!r})"


class InvalidProfileInputError(SherlockError):
    message = "The provided profile input is invalid or not supported."


class ProfileNotFoundError(SherlockError):
    message = "Profile not found."

    def __init__(self, profile_id: str) -> None:
        super().__init__(
            message=f"Profile '{profile_id}' not found.",
            profile_id=profile_id,
        )


class AnalysisNotFoundError(SherlockError):
    message = "Analysis not found."

    def __init__(self, analysis_id: str) -> None:
        super().__init__(
            message=f"Analysis '{analysis_id}' not found.",
            analysis_id=analysis_id,
        )


class DuplicateAnalysisError(SherlockError):
    message = "An analysis for this profile is already in progress."


class AnalysisFailedError(SherlockError):
    message = "The profile analysis pipeline failed."

    def __init__(self, reason: str, **context: Any) -> None:
        super().__init__(
            message=f"Analysis failed: {reason}",
            reason=reason,
            **context,
        )


class ExternalServiceError(SherlockError):
    message = "A downstream service returned an error."

    def __init__(self, service: str, reason: str) -> None:
        super().__init__(
            message=f"External service '{service}' failed: {reason}",
            service=service,
            reason=reason,
        )