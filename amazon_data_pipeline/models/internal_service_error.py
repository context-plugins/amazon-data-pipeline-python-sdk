from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServiceError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Description of the error message."""


class InternalServiceErrorDict(TypedDict):
    message: NotRequired[str]
