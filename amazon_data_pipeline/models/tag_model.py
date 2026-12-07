from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str
    """The key name of a tag defined by a user. For more information, see Controlling User Access to Pipelines in the
    AWS Data Pipeline Developer Guide."""

    value: str
    """The optional value portion of a tag defined by a user. For more information, see Controlling User Access to
    Pipelines in the AWS Data Pipeline Developer Guide."""


class TagModelDict(TypedDict):
    key: str
    value: str
