from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_object import TaskObject, TaskObjectDict


class PollForTaskOutput(SdkBaseModel):
    task_object: Optional[TaskObject] = Field(default=UNSET, alias="taskObject")


class PollForTaskOutputDict(TypedDict):
    task_object: NotRequired[TaskObjectDict]
