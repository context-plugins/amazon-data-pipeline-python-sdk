from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldModel(SdkBaseModel):
    key: str
    """The field identifier."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    """The field value, expressed as a String."""

    ref_value: Optional[str] = Field(default=UNSET, alias="refValue")
    """The field value, expressed as the identifier of another object."""


class FieldModelDict(TypedDict):
    key: str
    string_value: NotRequired[str]
    ref_value: NotRequired[str]
