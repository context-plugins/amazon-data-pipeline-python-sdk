from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetReportTaskRunnerHeartbeat(str, Enum):
    DATA_PIPELINE_REPORT_TASK_RUNNER_HEARTBEAT = "DataPipeline.ReportTaskRunnerHeartbeat"

    __str__ = str.__str__


XAmzTargetReportTaskRunnerHeartbeatOrStr: TypeAlias = Annotated[
    XAmzTargetReportTaskRunnerHeartbeat | str, open_enum_validator(XAmzTargetReportTaskRunnerHeartbeat)
]
