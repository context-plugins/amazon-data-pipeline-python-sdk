from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetStatusInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline that contains the objects."""

    object_ids: list[str] = Field(alias="objectIds")
    """The IDs of the objects. The corresponding objects can be either physical or components, but not a mix of both
    types."""

    status: str
    """The status to be set on all the objects specified in objectIds. For components, use PAUSE or RESUME. For
    instances, use TRY_CANCEL, RERUN, or MARK_FINISHED."""


class SetStatusInputDict(TypedDict):
    pipeline_id: str
    object_ids: list[str]
    status: str
