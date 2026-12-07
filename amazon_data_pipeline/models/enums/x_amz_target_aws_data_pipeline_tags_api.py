from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDataPipelineTagsApi(str, Enum):
    DATA_PIPELINE_ADD_TAGS = "DataPipeline.AddTags"

    __str__ = str.__str__


XAmzTargetAwsDataPipelineTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDataPipelineTagsApi | str, open_enum_validator(XAmzTargetAwsDataPipelineTagsApi)
]
