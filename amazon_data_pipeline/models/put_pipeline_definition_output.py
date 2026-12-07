from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_error import ValidationError, ValidationErrorDict
from .validation_warning import ValidationWarning, ValidationWarningDict


class PutPipelineDefinitionOutput(SdkBaseModel):
    validation_errors: Optional[list[ValidationError]] = Field(default=UNSET, alias="validationErrors")
    """The validation errors that are associated with the objects defined in pipelineObjects."""

    validation_warnings: Optional[list[ValidationWarning]] = Field(default=UNSET, alias="validationWarnings")
    """The validation warnings that are associated with the objects defined in pipelineObjects."""

    errored: bool
    """Indicates whether there were validation errors, and the pipeline definition is stored but cannot be activated
    until you correct the pipeline and call PutPipelineDefinition to commit the corrected pipeline."""


class PutPipelineDefinitionOutputDict(TypedDict):
    validation_errors: NotRequired[list[ValidationErrorDict]]
    validation_warnings: NotRequired[list[ValidationWarningDict]]
    errored: bool
