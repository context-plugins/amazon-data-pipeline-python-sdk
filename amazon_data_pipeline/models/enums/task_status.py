from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskStatus(str, Enum):
    """If FINISHED, the task successfully completed. If FAILED, the task ended unsuccessfully. Preconditions use
    false."""

    FINISHED = "FINISHED"
    FAILED = "FAILED"
    FALSE = "FALSE"

    __str__ = str.__str__


TaskStatusOrStr: TypeAlias = Annotated[TaskStatus | str, open_enum_validator(TaskStatus)]
