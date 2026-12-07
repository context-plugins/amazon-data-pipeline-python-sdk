from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeletePipelineErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeletePipelineError:
    def map(self, status_code: int, content: bytes) -> DeletePipelineErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_pipeline_error_mapper: Final[ErrorMapper[DeletePipelineErrorBody]] = _DeletePipelineError()
