from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

QueryObjects2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _QueryObjects2Error:
    def map(self, status_code: int, content: bytes) -> QueryObjects2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


query_objects2_error_mapper: Final[ErrorMapper[QueryObjects2ErrorBody]] = _QueryObjects2Error()
