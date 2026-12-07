from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ReportTaskProgressErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ReportTaskProgressError:
    def map(self, status_code: int, content: bytes) -> ReportTaskProgressErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


report_task_progress_error_mapper: Final[ErrorMapper[ReportTaskProgressErrorBody]] = _ReportTaskProgressError()
