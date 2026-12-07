from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationWarning(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the object that contains the validation warning."""

    warnings: Optional[list[str]] = UNSET
    """A description of the validation warning."""


class ValidationWarningDict(TypedDict):
    id: NotRequired[str]
    warnings: NotRequired[list[str]]
