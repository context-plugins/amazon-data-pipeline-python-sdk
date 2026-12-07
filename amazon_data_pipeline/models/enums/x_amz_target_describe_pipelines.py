from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePipelines(str, Enum):
    DATA_PIPELINE_DESCRIBE_PIPELINES = "DataPipeline.DescribePipelines"

    __str__ = str.__str__


XAmzTargetDescribePipelinesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePipelines | str, open_enum_validator(XAmzTargetDescribePipelines)
]
