from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPollForTask(str, Enum):
    DATA_PIPELINE_POLL_FOR_TASK = "DataPipeline.PollForTask"

    __str__ = str.__str__


XAmzTargetPollForTaskOrStr: TypeAlias = Annotated[
    XAmzTargetPollForTask | str, open_enum_validator(XAmzTargetPollForTask)
]
