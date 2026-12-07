from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribePipelinesInput(SdkBaseModel):
    pipeline_ids: list[str] = Field(alias="pipelineIds")
    """The IDs of the pipelines to describe. You can pass as many as 25 identifiers in a single call. To obtain pipeline
    IDs, call ListPipelines."""


class DescribePipelinesInputDict(TypedDict):
    pipeline_ids: list[str]
