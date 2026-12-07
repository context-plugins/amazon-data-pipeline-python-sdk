from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryObjectsOutput(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """The identifiers that match the query selectors."""

    marker: Optional[str] = UNSET
    """The starting point for the next page of results. To view the next page of results, call QueryObjects again with
    this marker value. If the value is null, there are no more results."""

    has_more_results: Optional[bool] = Field(default=UNSET, alias="hasMoreResults")
    """Indicates whether there are more results that can be obtained by a subsequent call."""


class QueryObjectsOutputDict(TypedDict):
    ids: NotRequired[list[str]]
    marker: NotRequired[str]
    has_more_results: NotRequired[bool]
