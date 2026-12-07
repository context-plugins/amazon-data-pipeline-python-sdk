from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivatePipeline2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivatePipeline2Error:
    def map(self, status_code: int, content: bytes) -> ActivatePipeline2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activate_pipeline2_error_mapper: Final[ErrorMapper[ActivatePipeline2ErrorBody]] = _ActivatePipeline2Error()
