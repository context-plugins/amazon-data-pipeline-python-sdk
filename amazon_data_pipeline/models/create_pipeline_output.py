from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreatePipelineOutput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID that AWS Data Pipeline assigns the newly created pipeline. For example, df-06372391ZG65EXAMPLE."""


class CreatePipelineOutputDict(TypedDict):
    pipeline_id: str
