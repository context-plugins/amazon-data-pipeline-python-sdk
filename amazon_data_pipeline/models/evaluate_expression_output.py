from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluateExpressionOutput(SdkBaseModel):
    evaluated_expression: str = Field(alias="evaluatedExpression")
    """The evaluated expression."""


class EvaluateExpressionOutputDict(TypedDict):
    evaluated_expression: str
