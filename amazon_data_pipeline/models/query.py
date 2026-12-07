from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .selector import Selector, SelectorDict


class Query(SdkBaseModel):
    selectors: Optional[list[Selector]] = UNSET
    """List of selectors that define the query. An object must satisfy all of the selectors to match the query."""


class QueryDict(TypedDict):
    selectors: NotRequired[list[SelectorDict]]
