from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveTagsInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The keys of the tags to remove."""


class RemoveTagsInputDict(TypedDict):
    pipeline_id: str
    tag_keys: list[str]
