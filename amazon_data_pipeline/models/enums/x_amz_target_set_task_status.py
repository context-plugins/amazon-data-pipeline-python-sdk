from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetTaskStatus(str, Enum):
    DATA_PIPELINE_SET_TASK_STATUS = "DataPipeline.SetTaskStatus"

    __str__ = str.__str__


XAmzTargetSetTaskStatusOrStr: TypeAlias = Annotated[
    XAmzTargetSetTaskStatus | str, open_enum_validator(XAmzTargetSetTaskStatus)
]
