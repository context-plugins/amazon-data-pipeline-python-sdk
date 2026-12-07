from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePipeline(str, Enum):
    DATA_PIPELINE_DELETE_PIPELINE = "DataPipeline.DeletePipeline"

    __str__ = str.__str__


XAmzTargetDeletePipelineOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePipeline | str, open_enum_validator(XAmzTargetDeletePipeline)
]
