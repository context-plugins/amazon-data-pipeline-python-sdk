from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pipeline_description import PipelineDescription, PipelineDescriptionDict


class DescribePipelinesOutput(SdkBaseModel):
    pipeline_description_list: list[PipelineDescription] = Field(alias="pipelineDescriptionList")
    """An array of descriptions for the specified pipelines."""


class DescribePipelinesOutputDict(TypedDict):
    pipeline_description_list: list[PipelineDescriptionDict]
