from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operator import Operator, OperatorDict


class Selector(SdkBaseModel):
    field_name: Optional[str] = Field(default=UNSET, alias="fieldName")
    """The name of the field that the operator will be applied to. The field name is the "key" portion of the field
    definition in the pipeline definition syntax that is used by the AWS Data Pipeline API. If the field is not set on
    the object, the condition fails."""

    operator: Optional[Operator] = UNSET


class SelectorDict(TypedDict):
    field_name: NotRequired[str]
    operator: NotRequired[OperatorDict]
