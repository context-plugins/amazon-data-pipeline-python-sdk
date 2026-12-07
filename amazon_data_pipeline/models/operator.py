from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class Operator(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The logical operation to be performed: equal (EQ), equal reference (REF_EQ), less than or equal (LE), greater
    than or equal (GE), or between (BETWEEN). Equal reference (REF_EQ) can be used only with reference fields. The other
    comparison types can be used only with String fields. The comparison types you can use apply only to certain object
    fields, as detailed below. The comparison operators EQ and REF_EQ act on the following fields: name @sphere parent
    @componentParent @instanceParent @status @scheduledStartTime @scheduledEndTime @actualStartTime @actualEndTime The
    comparison operators GE, LE"""

    values: Optional[list[str]] = UNSET
    """The value that the actual field value will be compared with."""


class OperatorDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    values: NotRequired[list[str]]
