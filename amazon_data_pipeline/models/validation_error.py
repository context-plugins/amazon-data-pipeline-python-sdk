from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationError(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the object that contains the validation error."""

    errors: Optional[list[str]] = UNSET
    """A description of the validation error."""


class ValidationErrorDict(TypedDict):
    id: NotRequired[str]
    errors: NotRequired[list[str]]
