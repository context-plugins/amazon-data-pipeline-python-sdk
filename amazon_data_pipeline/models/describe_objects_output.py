from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_object import PipelineObject, PipelineObjectDict


class DescribeObjectsOutput(SdkBaseModel):
    pipeline_objects: list[PipelineObject] = Field(alias="pipelineObjects")
    """An array of object definitions."""

    marker: Optional[str] = UNSET
    """The starting point for the next page of results. To view the next page of results, call DescribeObjects again
    with this marker value. If the value is null, there are no more results."""

    has_more_results: Optional[bool] = Field(default=UNSET, alias="hasMoreResults")
    """Indicates whether there are more results to return."""


class DescribeObjectsOutputDict(TypedDict):
    pipeline_objects: list[PipelineObjectDict]
    marker: NotRequired[str]
    has_more_results: NotRequired[bool]
