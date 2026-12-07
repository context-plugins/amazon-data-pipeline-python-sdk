from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeObjectsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeObjectsError:
    def map(self, status_code: int, content: bytes) -> DescribeObjectsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_objects_error_mapper: Final[ErrorMapper[DescribeObjectsErrorBody]] = _DescribeObjectsError()
