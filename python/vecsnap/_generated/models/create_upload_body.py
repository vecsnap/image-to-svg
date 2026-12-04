from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.create_upload_body_content_type import (
    CreateUploadBodyContentType,
    check_create_upload_body_content_type,
)

T = TypeVar("T", bound="CreateUploadBody")


@_attrs_define
class CreateUploadBody:
    """
    Attributes:
        content_type (CreateUploadBodyContentType): The file's media type.
        size_bytes (float): The file's exact size in bytes.
    """

    content_type: CreateUploadBodyContentType
    size_bytes: float

    def to_dict(self) -> dict[str, Any]:
        content_type: str = self.content_type

        size_bytes = self.size_bytes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "contentType": content_type,
                "sizeBytes": size_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        content_type = check_create_upload_body_content_type(d.pop("contentType"))

        size_bytes = d.pop("sizeBytes")

        create_upload_body = cls(
            content_type=content_type,
            size_bytes=size_bytes,
        )

        return create_upload_body
