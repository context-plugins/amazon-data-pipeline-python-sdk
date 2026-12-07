from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter_object import ParameterObject, ParameterObjectDict
from .parameter_value import ParameterValue, ParameterValueDict
from .pipeline_object import PipelineObject, PipelineObjectDict


class GetPipelineDefinitionOutput(SdkBaseModel):
    pipeline_objects: Optional[list[PipelineObject]] = Field(default=UNSET, alias="pipelineObjects")
    """The objects defined in the pipeline."""

    parameter_objects: Optional[list[ParameterObject]] = Field(default=UNSET, alias="parameterObjects")
    """The parameter objects used in the pipeline definition."""

    parameter_values: Optional[list[ParameterValue]] = Field(default=UNSET, alias="parameterValues")
    """The parameter values used in the pipeline definition."""


class GetPipelineDefinitionOutputDict(TypedDict):
    pipeline_objects: NotRequired[list[PipelineObjectDict]]
    parameter_objects: NotRequired[list[ParameterObjectDict]]
    parameter_values: NotRequired[list[ParameterValueDict]]
