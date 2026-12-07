from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParameterValue(SdkBaseModel):
    id: str
    """The ID of the parameter value."""

    string_value: str = Field(alias="stringValue")
    """The field value, expressed as a String."""


class ParameterValueDict(TypedDict):
    id: str
    string_value: str
