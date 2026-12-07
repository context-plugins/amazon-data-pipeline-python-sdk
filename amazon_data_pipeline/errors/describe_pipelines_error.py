from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribePipelinesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribePipelinesError:
    def map(self, status_code: int, content: bytes) -> DescribePipelinesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_pipelines_error_mapper: Final[ErrorMapper[DescribePipelinesErrorBody]] = _DescribePipelinesError()
