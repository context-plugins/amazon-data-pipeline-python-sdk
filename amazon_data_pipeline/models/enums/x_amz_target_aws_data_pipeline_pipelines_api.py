from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataPipelinePipelinesApi(str, Enum):
    DATA_PIPELINE_CREATE_PIPELINE = "DataPipeline.CreatePipeline"

    __str__ = str.__str__


XAmzTargetAwsDataPipelinePipelinesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataPipelinePipelinesApi | str, open_enum_validator(XAmzTargetAwsDataPipelinePipelinesApi)
]
