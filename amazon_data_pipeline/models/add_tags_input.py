from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline."""

    tags: list[TagModel]
    """The tags to add, as key/value pairs."""


class AddTagsInputDict(TypedDict):
    pipeline_id: str
    tags: list[TagModelDict]
