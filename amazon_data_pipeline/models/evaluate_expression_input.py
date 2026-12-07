from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluateExpressionInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline."""

    object_id: str = Field(alias="objectId")
    """The ID of the object."""

    expression: str
    """The expression to evaluate."""


class EvaluateExpressionInputDict(TypedDict):
    pipeline_id: str
    object_id: str
    expression: str
