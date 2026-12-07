from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_identity import InstanceIdentity, InstanceIdentityDict


class PollForTaskInput(SdkBaseModel):
    worker_group: str = Field(alias="workerGroup")
    """The type of task the task runner is configured to accept and process. The worker group is set as a field on
    objects in the pipeline when they are created. You can only specify a single value for workerGroup in the call to
    PollForTask. There are no wildcard values permitted in workerGroup; the string must be an exact, case-sensitive,
    match."""

    hostname: Optional[str] = UNSET
    """The public DNS name of the calling task runner."""

    instance_identity: Optional[InstanceIdentity] = Field(default=UNSET, alias="instanceIdentity")


class PollForTaskInputDict(TypedDict):
    worker_group: str
    hostname: NotRequired[str]
    instance_identity: NotRequired[InstanceIdentityDict]
