from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetQueryObjects(str, Enum):
    DATA_PIPELINE_QUERY_OBJECTS = "DataPipeline.QueryObjects"

    __str__ = str.__str__


XAmzTargetQueryObjectsOrStr: TypeAlias = Annotated[
    XAmzTargetQueryObjects | str, open_enum_validator(XAmzTargetQueryObjects)
]
