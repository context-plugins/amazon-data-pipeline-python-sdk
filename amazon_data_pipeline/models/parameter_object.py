from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .parameter_attribute import ParameterAttribute, ParameterAttributeDict


class ParameterObject(SdkBaseModel):
    id: str
    """The ID of the parameter object."""

    attributes: list[ParameterAttribute]
    """The attributes of the parameter object."""


class ParameterObjectDict(TypedDict):
    id: str
    attributes: list[ParameterAttributeDict]
