from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipelineIdName(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the pipeline that was assigned by AWS Data Pipeline. This is a string of the form
    df-297EG78HU43EEXAMPLE."""

    name: Optional[str] = UNSET
    """The name of the pipeline."""


class PipelineIdNameDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
