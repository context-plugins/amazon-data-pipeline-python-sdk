from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeObjects(str, Enum):
    DATA_PIPELINE_DESCRIBE_OBJECTS = "DataPipeline.DescribeObjects"

    __str__ = str.__str__


XAmzTargetDescribeObjectsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeObjects | str, open_enum_validator(XAmzTargetDescribeObjects)
]
