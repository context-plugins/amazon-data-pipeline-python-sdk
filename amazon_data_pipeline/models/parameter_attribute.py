from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParameterAttribute(SdkBaseModel):
    key: str
    """The field identifier."""

    string_value: str = Field(alias="stringValue")
    """The field value, expressed as a String."""


class ParameterAttributeDict(TypedDict):
    key: str
    string_value: str
