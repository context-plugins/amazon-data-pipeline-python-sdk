from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetTaskStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetTaskStatusError:
    def map(self, status_code: int, content: bytes) -> SetTaskStatusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_task_status_error_mapper: Final[ErrorMapper[SetTaskStatusErrorBody]] = _SetTaskStatusError()
