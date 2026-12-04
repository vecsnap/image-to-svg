from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="DownloadConversionResponse200")


@_attrs_define
class DownloadConversionResponse200:
    """
    Attributes:
        url (str): Served from the storage domain; valid for `expiresIn` seconds.
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
        filename (str): What the file saves as.
        format_ (str): The format's id.
    """

    url: str
    expires_in: int
    filename: str
    format_: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_in = self.expires_in

        filename = self.filename

        format_ = self.format_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "expiresIn": expires_in,
                "filename": filename,
                "format": format_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        url = d.pop("url")

        expires_in = d.pop("expiresIn")

        filename = d.pop("filename")

        format_ = d.pop("format")

        download_conversion_response_200 = cls(
            url=url,
            expires_in=expires_in,
            filename=filename,
            format_=format_,
        )

        download_conversion_response_200.additional_properties = d
        return download_conversion_response_200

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
