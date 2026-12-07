from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PollForTaskErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PollForTaskError:
    def map(self, status_code: int, content: bytes) -> PollForTaskErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


poll_for_task_error_mapper: Final[ErrorMapper[PollForTaskErrorBody]] = _PollForTaskError()
