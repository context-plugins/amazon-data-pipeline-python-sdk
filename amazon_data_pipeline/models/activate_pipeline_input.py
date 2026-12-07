from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .parameter_value import ParameterValue, ParameterValueDict


class ActivatePipelineInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline."""

    parameter_values: Optional[list[ParameterValue]] = Field(default=UNSET, alias="parameterValues")
    """A list of parameter values to pass to the pipeline at activation."""

    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTimestamp")
    """The date and time to resume the pipeline. By default, the pipeline resumes from the last completed execution."""


class ActivatePipelineInputDict(TypedDict):
    pipeline_id: str
    parameter_values: NotRequired[list[ParameterValueDict]]
    start_timestamp: NotRequired[RFC3339DateTime]
