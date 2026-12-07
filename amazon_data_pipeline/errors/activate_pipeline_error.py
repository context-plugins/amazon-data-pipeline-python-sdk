from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivatePipelineErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivatePipelineError:
    def map(self, status_code: int, content: bytes) -> ActivatePipelineErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activate_pipeline_error_mapper: Final[ErrorMapper[ActivatePipelineErrorBody]] = _ActivatePipelineError()
