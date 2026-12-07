from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutPipelineDefinition(str, Enum):
    DATA_PIPELINE_PUT_PIPELINE_DEFINITION = "DataPipeline.PutPipelineDefinition"

    __str__ = str.__str__


XAmzTargetPutPipelineDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetPutPipelineDefinition | str, open_enum_validator(XAmzTargetPutPipelineDefinition)
]
