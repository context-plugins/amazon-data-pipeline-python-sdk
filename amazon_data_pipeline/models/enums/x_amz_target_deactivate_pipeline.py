from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeactivatePipeline(str, Enum):
    DATA_PIPELINE_DEACTIVATE_PIPELINE = "DataPipeline.DeactivatePipeline"

    __str__ = str.__str__


XAmzTargetDeactivatePipelineOrStr: TypeAlias = Annotated[
    XAmzTargetDeactivatePipeline | str, open_enum_validator(XAmzTargetDeactivatePipeline)
]
