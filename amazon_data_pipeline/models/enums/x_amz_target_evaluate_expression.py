from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEvaluateExpression(str, Enum):
    DATA_PIPELINE_EVALUATE_EXPRESSION = "DataPipeline.EvaluateExpression"

    __str__ = str.__str__


XAmzTargetEvaluateExpressionOrStr: TypeAlias = Annotated[
    XAmzTargetEvaluateExpression | str, open_enum_validator(XAmzTargetEvaluateExpression)
]
