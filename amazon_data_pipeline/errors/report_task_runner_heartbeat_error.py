from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ReportTaskRunnerHeartbeatErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ReportTaskRunnerHeartbeatError:
    def map(self, status_code: int, content: bytes) -> ReportTaskRunnerHeartbeatErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


report_task_runner_heartbeat_error_mapper: Final[
    ErrorMapper[ReportTaskRunnerHeartbeatErrorBody]
] = _ReportTaskRunnerHeartbeatError()
