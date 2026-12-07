from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddTagsError:
    def map(self, status_code: int, content: bytes) -> AddTagsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_tags_error_mapper: Final[ErrorMapper[AddTagsErrorBody]] = _AddTagsError()
