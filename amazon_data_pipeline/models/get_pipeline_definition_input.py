from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetPipelineDefinitionInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline."""

    version: Optional[str] = UNSET
    """The version of the pipeline definition to retrieve. Set this parameter to latest (default) to use the last
    definition saved to the pipeline or active to use the last definition that was activated."""


class GetPipelineDefinitionInputDict(TypedDict):
    pipeline_id: str
    version: NotRequired[str]
