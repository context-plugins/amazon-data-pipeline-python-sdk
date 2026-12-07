from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query import Query, QueryDict


class QueryObjectsInput(SdkBaseModel):
    pipeline_id: str = Field(alias="pipelineId")
    """The ID of the pipeline."""

    query: Optional[Query] = UNSET
    sphere: str
    """Indicates whether the query applies to components or instances. The possible values are: COMPONENT, INSTANCE, and
    ATTEMPT."""

    marker: Optional[str] = UNSET
    """The starting point for the results to be returned. For the first call, this value should be empty. As long as
    there are more results, continue to call QueryObjects with the marker value from the previous call to retrieve the
    next set of results."""

    limit: Optional[int] = UNSET
    """The maximum number of object names that QueryObjects will return in a single call. The default value is 100."""


class QueryObjectsInputDict(TypedDict):
    pipeline_id: str
    query: NotRequired[QueryDict]
    sphere: str
    marker: NotRequired[str]
    limit: NotRequired[int]
