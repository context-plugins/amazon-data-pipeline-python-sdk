from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeactivatePipeline2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeactivatePipeline2Error:
    def map(self, status_code: int, content: bytes) -> DeactivatePipeline2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deactivate_pipeline2_error_mapper: Final[ErrorMapper[DeactivatePipeline2ErrorBody]] = _DeactivatePipeline2Error()
