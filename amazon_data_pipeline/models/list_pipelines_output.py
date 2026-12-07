from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_id_name import PipelineIdName, PipelineIdNameDict


class ListPipelinesOutput(SdkBaseModel):
    pipeline_id_list: list[PipelineIdName] = Field(alias="pipelineIdList")
    """The pipeline identifiers. If you require additional information about the pipelines, you can use these
    identifiers to call DescribePipelines and GetPipelineDefinition."""

    marker: Optional[str] = UNSET
    """The starting point for the next page of results. To view the next page of results, call ListPipelinesOutput again
    with this marker value. If the value is null, there are no more results."""

    has_more_results: Optional[bool] = Field(default=UNSET, alias="hasMoreResults")
    """Indicates whether there are more results that can be obtained by a subsequent call."""


class ListPipelinesOutputDict(TypedDict):
    pipeline_id_list: list[PipelineIdNameDict]
    marker: NotRequired[str]
    has_more_results: NotRequired[bool]
