from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetStatus(str, Enum):
    DATA_PIPELINE_SET_STATUS = "DataPipeline.SetStatus"

    __str__ = str.__str__


XAmzTargetSetStatusOrStr: TypeAlias = Annotated[XAmzTargetSetStatus | str, open_enum_validator(XAmzTargetSetStatus)]
