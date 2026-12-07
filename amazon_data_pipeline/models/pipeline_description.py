from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_model import FieldModel, FieldModelDict
from .tag_model import TagModel, TagModelDict


class PipelineDescription(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The pipeline identifier that was assigned by AWS Data Pipeline. This is a string of the form
    df-297EG78HU43EEXAMPLE."""

    name: str
    """The name of the pipeline."""

    fields: list[FieldModel]
    """A list of read-only fields that contain metadata about the pipeline: @userId, @accountId, and @pipelineState."""

    description: Optional[str] = UNSET
    """Description of the pipeline."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of tags to associated with a pipeline. Tags let you control access to pipelines. For more information, see
    Controlling User Access to Pipelines in the AWS Data Pipeline Developer Guide."""


class PipelineDescriptionDict(TypedDict):
    pipeline_id: str
    name: str
    fields: list[FieldModelDict]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
