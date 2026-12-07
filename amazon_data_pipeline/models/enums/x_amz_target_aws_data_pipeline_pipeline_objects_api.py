from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataPipelinePipelineObjectsApi(str, Enum):
    DATA_PIPELINE_GET_PIPELINE_DEFINITION = "DataPipeline.GetPipelineDefinition"

    __str__ = str.__str__


XAmzTargetAwsDataPipelinePipelineObjectsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataPipelinePipelineObjectsApi | str, open_enum_validator(XAmzTargetAwsDataPipelinePipelineObjectsApi)
]
