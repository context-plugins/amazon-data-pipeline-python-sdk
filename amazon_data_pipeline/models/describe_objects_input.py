from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeObjectsInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline that contains the object definitions."""

    object_ids: list[str] = Field(alias="objectIds")
    """The IDs of the pipeline objects that contain the definitions to be described. You can pass as many as 25
    identifiers in a single call to DescribeObjects."""

    evaluate_expressions: Optional[bool] = Field(default=UNSET, alias="evaluateExpressions")
    """Indicates whether any expressions in the object should be evaluated when the object descriptions are returned."""

    marker: Optional[str] = UNSET
    """The starting point for the results to be returned. For the first call, this value should be empty. As long as
    there are more results, continue to call DescribeObjects with the marker value from the previous call to retrieve
    the next set of results."""


class DescribeObjectsInputDict(TypedDict):
    pipeline_id: str
    object_ids: list[str]
    evaluate_expressions: NotRequired[bool]
    marker: NotRequired[str]
