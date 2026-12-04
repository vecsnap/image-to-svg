from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="CreateUploadResponse200")


@_attrs_define
class CreateUploadResponse200:
    """
    Attributes:
        upload_url (str): PUT the file's bytes here, with this `contentType` and `contentLength`.
        input_key (str): Name it in POST /conversions as `inputKey`.
        content_type (str):
        content_length (int): The exact body length the URL is signed for.
        expires_in (int): Seconds the URL stays valid.
    """

    upload_url: str
    input_key: str
    content_type: str
    content_length: int
    expires_in: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        upload_url = self.upload_url

        input_key = self.input_key

        content_type = self.content_type

        content_length = self.content_length

        expires_in = self.expires_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uploadUrl": upload_url,
                "inputKey": input_key,
                "contentType": content_type,
                "contentLength": content_length,
                "expiresIn": expires_in,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        upload_url = d.pop("uploadUrl")

        input_key = d.pop("inputKey")

        content_type = d.pop("contentType")

        content_length = d.pop("contentLength")

        expires_in = d.pop("expiresIn")

        create_upload_response_200 = cls(
            upload_url=upload_url,
            input_key=input_key,
            content_type=content_type,
            content_length=content_length,
            expires_in=expires_in,
        )

        create_upload_response_200.additional_properties = d
        return create_upload_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
