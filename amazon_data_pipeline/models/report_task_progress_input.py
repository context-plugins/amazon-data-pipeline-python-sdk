from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_model import FieldModel, FieldModelDict


class ReportTaskProgressInput(SdkBaseModel):
    task_id: str = Field(alias="taskId")
    """The ID of the task assigned to the task runner. This value is provided in the response for PollForTask."""

    fields: Optional[list[FieldModel]] = UNSET
    """Key-value pairs that define the properties of the ReportTaskProgressInput object."""


class ReportTaskProgressInputDict(TypedDict):
    task_id: str
    fields: NotRequired[list[FieldModelDict]]
