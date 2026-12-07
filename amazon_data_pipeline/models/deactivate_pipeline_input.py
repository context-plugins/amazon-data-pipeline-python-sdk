from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeactivatePipelineInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline."""

    cancel_active: Optional[bool] = Field(default=UNSET, alias="cancelActive")
    """Indicates whether to cancel any running objects. The default is true, which sets the state of any running objects
    to CANCELED. If this value is false, the pipeline is deactivated after all running objects finish."""


class DeactivatePipelineInputDict(TypedDict):
    pipeline_id: str
    cancel_active: NotRequired[bool]
