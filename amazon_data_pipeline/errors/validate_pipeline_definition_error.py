from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ValidatePipelineDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ValidatePipelineDefinitionError:
    def map(self, status_code: int, content: bytes) -> ValidatePipelineDefinitionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


validate_pipeline_definition_error_mapper: Final[
    ErrorMapper[ValidatePipelineDefinitionErrorBody]
] = _ValidatePipelineDefinitionError()
