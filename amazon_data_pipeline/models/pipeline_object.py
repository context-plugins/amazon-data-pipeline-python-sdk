from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .field_model import FieldModel, FieldModelDict


class PipelineObject(SdkBaseModel):
    id: str
    """The ID of the object."""

    name: str
    """The name of the object."""

    fields: list[FieldModel]
    """Key-value pairs that define the properties of the object."""


class PipelineObjectDict(TypedDict):
    id: str
    name: str
    fields: list[FieldModelDict]
