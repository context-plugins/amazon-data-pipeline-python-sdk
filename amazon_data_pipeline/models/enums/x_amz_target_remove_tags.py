from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveTags(str, Enum):
    DATA_PIPELINE_REMOVE_TAGS = "DataPipeline.RemoveTags"

    __str__ = str.__str__


XAmzTargetRemoveTagsOrStr: TypeAlias = Annotated[XAmzTargetRemoveTags | str, open_enum_validator(XAmzTargetRemoveTags)]
