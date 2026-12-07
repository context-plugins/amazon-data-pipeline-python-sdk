from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReportTaskRunnerHeartbeatOutput(SdkBaseModel):
    terminate: bool
    """Indicates whether the calling task runner should terminate."""


class ReportTaskRunnerHeartbeatOutputDict(TypedDict):
    terminate: bool
