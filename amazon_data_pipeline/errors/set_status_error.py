from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetStatusError:
    def map(self, status_code: int, content: bytes) -> SetStatusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_status_error_mapper: Final[ErrorMapper[SetStatusErrorBody]] = _SetStatusError()
