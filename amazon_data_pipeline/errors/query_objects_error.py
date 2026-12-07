from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

QueryObjectsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _QueryObjectsError:
    def map(self, status_code: int, content: bytes) -> QueryObjectsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


query_objects_error_mapper: Final[ErrorMapper[QueryObjectsErrorBody]] = _QueryObjectsError()
