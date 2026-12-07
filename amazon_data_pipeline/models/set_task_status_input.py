from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.task_status import TaskStatusOrStr


class SetTaskStatusInput(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """The ID of the task assigned to the task runner. This value is provided in the response for PollForTask."""

    task_status: TaskStatusOrStr = Field(alias="taskStatus")
    """If FINISHED, the task successfully completed. If FAILED, the task ended unsuccessfully. Preconditions use
    false."""

    error_id: Optional[str] = Field(default=UNSET, alias="errorId")
    """If an error occurred during the task, this value specifies the error code. This value is set on the physical
    attempt object. It is used to display error information to the user. It should not start with string "Service_"
    which is reserved by the system."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """If an error occurred during the task, this value specifies a text description of the error. This value is set on
    the physical attempt object. It is used to display error information to the user. The web service does not parse
    this value."""

    error_stack_trace: Optional[str] = Field(default=UNSET, alias="errorStackTrace")
    """If an error occurred during the task, this value specifies the stack trace associated with the error. This value
    is set on the physical attempt object. It is used to display error information to the user. The web service does not
    parse this value."""


class SetTaskStatusInputDict(TypedDict):
    task_id: str
    task_status: TaskStatusOrStr
    error_id: NotRequired[str]
    error_message: NotRequired[str]
    error_stack_trace: NotRequired[str]
