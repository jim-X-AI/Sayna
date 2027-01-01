from dataclasses import dataclass


@dataclass(frozen=True)
class Outcome:
    success: bool
    content: str | None
    chat: str | None
    failure_reason: Exception | None
