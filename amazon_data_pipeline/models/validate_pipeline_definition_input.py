from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter_object import ParameterObject, ParameterObjectDict
from .parameter_value import ParameterValue, ParameterValueDict
from .pipeline_object import PipelineObject, PipelineObjectDict


class ValidatePipelineDefinitionInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline."""

    pipeline_objects: list[PipelineObject] = Field(alias="pipelineObjects")
    """The objects that define the pipeline changes to validate against the pipeline."""

    parameter_objects: Optional[list[ParameterObject]] = Field(default=UNSET, alias="parameterObjects")
    """The parameter objects used with the pipeline."""

    parameter_values: Optional[list[ParameterValue]] = Field(default=UNSET, alias="parameterValues")
    """The parameter values used with the pipeline."""


class ValidatePipelineDefinitionInputDict(TypedDict):
    pipeline_id: str
    pipeline_objects: list[PipelineObjectDict]
    parameter_objects: NotRequired[list[ParameterObjectDict]]
    parameter_values: NotRequired[list[ParameterValueDict]]
