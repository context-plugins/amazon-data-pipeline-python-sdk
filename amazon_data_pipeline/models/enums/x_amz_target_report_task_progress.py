from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetReportTaskProgress(str, Enum):
    DATA_PIPELINE_REPORT_TASK_PROGRESS = "DataPipeline.ReportTaskProgress"

    __str__ = str.__str__


XAmzTargetReportTaskProgressOrStr: TypeAlias = Annotated[
    XAmzTargetReportTaskProgress | str, open_enum_validator(XAmzTargetReportTaskProgress)
]
