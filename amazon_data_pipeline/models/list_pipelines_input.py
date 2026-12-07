from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPipelinesInput(SdkBaseModel):
    marker: Optional[str] = UNSET
    """The starting point for the results to be returned. For the first call, this value should be empty. As long as
    there are more results, continue to call ListPipelines with the marker value from the previous call to retrieve the
    next set of results."""


class ListPipelinesInputDict(TypedDict):
    marker: NotRequired[str]
