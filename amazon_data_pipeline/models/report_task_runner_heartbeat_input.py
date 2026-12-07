from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReportTaskRunnerHeartbeatInput(SdkBaseModel):
    taskrunner_id: str = Field(alias="taskrunnerId")
    """The ID of the task runner. This value should be unique across your AWS account. In the case of AWS Data Pipeline
    Task Runner launched on a resource managed by AWS Data Pipeline, the web service provides a unique identifier when
    it launches the application. If you have written a custom task runner, you should assign a unique identifier for the
    task runner."""

    worker_group: Optional[str] = Field(default=UNSET, alias="workerGroup")
    """The type of task the task runner is configured to accept and process. The worker group is set as a field on
    objects in the pipeline when they are created. You can only specify a single value for workerGroup. There are no
    wildcard values permitted in workerGroup; the string must be an exact, case-sensitive, match."""

    hostname: Optional[str] = UNSET
    """The public DNS name of the task runner."""


class ReportTaskRunnerHeartbeatInputDict(TypedDict):
    taskrunner_id: str
    worker_group: NotRequired[str]
    hostname: NotRequired[str]
