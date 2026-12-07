from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The logical operation to be performed: equal (EQ), equal reference (REF_EQ), less than or equal (LE), greater
    than or equal (GE), or between (BETWEEN). Equal reference (REF_EQ) can be used only with reference fields. The other
    comparison types can be used only with String fields. The comparison types you can use apply only to certain object
    fields, as detailed below. The comparison operators EQ and REF_EQ act on the following fields: name @sphere parent
    @componentParent @instanceParent @status @scheduledStartTime @scheduledEndTime @actualStartTime @actualEndTime The
    comparison operators GE, LE"""

    EQ = "EQ"
    REF_EQ = "REF_EQ"
    LE = "LE"
    GE = "GE"
    BETWEEN = "BETWEEN"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
