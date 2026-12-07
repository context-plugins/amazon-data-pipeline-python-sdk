from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EvaluateExpressionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EvaluateExpressionError:
    def map(self, status_code: int, content: bytes) -> EvaluateExpressionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


evaluate_expression_error_mapper: Final[ErrorMapper[EvaluateExpressionErrorBody]] = _EvaluateExpressionError()
