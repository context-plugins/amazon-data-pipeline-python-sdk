from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceIdentity(SdkBaseModel):
    document: Optional[str] = UNSET
    """A description of an EC2 instance that is generated when the instance is launched and exposed to the instance via
    the instance metadata service in the form of a JSON representation of an object."""

    signature: Optional[str] = UNSET
    """A signature which can be used to verify the accuracy and authenticity of the information provided in the instance
    identity document."""


class InstanceIdentityDict(TypedDict):
    document: NotRequired[str]
    signature: NotRequired[str]
