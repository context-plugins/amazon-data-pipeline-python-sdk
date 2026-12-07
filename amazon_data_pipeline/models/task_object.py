from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_object import PipelineObject, PipelineObjectDict


class TaskObject(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """An internal identifier for the task. This ID is passed to the SetTaskStatus and ReportTaskProgress actions."""

    pipeline_id: Optional[str] = Field(default=UNSET, alias="pipelineId")
    """The ID of the pipeline that provided the task."""

    attempt_id: Optional[str] = Field(default=UNSET, alias="attemptId")
    """The ID of the pipeline task attempt object. AWS Data Pipeline uses this value to track how many times a task is
    attempted."""

    objects: Optional[dict[str, PipelineObject]] = UNSET
    """Connection information for the location where the task runner will publish the output of the task."""


class TaskObjectDict(TypedDict):
    task_id: NotRequired[str]
    pipeline_id: NotRequired[str]
    attempt_id: NotRequired[str]
    objects: NotRequired[dict[str, PipelineObjectDict]]
