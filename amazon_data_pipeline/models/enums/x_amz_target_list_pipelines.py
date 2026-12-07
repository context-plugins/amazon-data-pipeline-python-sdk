from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPipelines(str, Enum):
    DATA_PIPELINE_LIST_PIPELINES = "DataPipeline.ListPipelines"

    __str__ = str.__str__


XAmzTargetListPipelinesOrStr: TypeAlias = Annotated[
    XAmzTargetListPipelines | str, open_enum_validator(XAmzTargetListPipelines)
]
