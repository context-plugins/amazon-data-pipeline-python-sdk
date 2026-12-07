from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReportTaskProgressOutput(SdkBaseModel):
    canceled: bool
    """If true, the calling task runner should cancel processing of the task. The task runner does not need to call
    SetTaskStatus for canceled tasks."""


class ReportTaskProgressOutputDict(TypedDict):
    canceled: bool
