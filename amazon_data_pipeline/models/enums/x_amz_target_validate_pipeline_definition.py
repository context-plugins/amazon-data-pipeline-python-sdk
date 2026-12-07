from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetValidatePipelineDefinition(str, Enum):
    DATA_PIPELINE_VALIDATE_PIPELINE_DEFINITION = "DataPipeline.ValidatePipelineDefinition"

    __str__ = str.__str__


XAmzTargetValidatePipelineDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetValidatePipelineDefinition | str, open_enum_validator(XAmzTargetValidatePipelineDefinition)
]
