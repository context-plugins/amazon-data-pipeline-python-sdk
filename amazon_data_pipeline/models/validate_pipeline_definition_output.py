from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_error import ValidationError, ValidationErrorDict
from .validation_warning import ValidationWarning, ValidationWarningDict


class ValidatePipelineDefinitionOutput(SdkBaseModel):
    validation_errors: Optional[list[ValidationError]] = Field(default=UNSET, alias="validationErrors")
    """Any validation errors that were found."""

    validation_warnings: Optional[list[ValidationWarning]] = Field(default=UNSET, alias="validationWarnings")
    """Any validation warnings that were found."""

    errored: bool
    """Indicates whether there were validation errors."""


class ValidatePipelineDefinitionOutputDict(TypedDict):
    validation_errors: NotRequired[list[ValidationErrorDict]]
    validation_warnings: NotRequired[list[ValidationWarningDict]]
    errored: bool
