from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServiceErrorError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Description of the error message."""


class InternalServiceErrorErrorDict(TypedDict):
    message: NotRequired[str]
