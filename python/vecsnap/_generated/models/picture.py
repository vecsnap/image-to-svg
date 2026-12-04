from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.picture_of import PictureOf, check_picture_of

T = TypeVar("T", bound="Picture")


@_attrs_define
class Picture:
    """A picture of an image, signed for the hour.

    Attributes:
        url (str): The same URL for an hour: a browser's cache holds it.
        expires_in (int): Seconds left of the URL's life.
        of (PictureOf): What it shows: the drawing (`result`), or the upload a version is made from (`upload`).
    """

    url: str
    expires_in: int
    of: PictureOf
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_in = self.expires_in

        of: str = self.of

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "expiresIn": expires_in,
                "of": of,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        url = d.pop("url")

        expires_in = d.pop("expiresIn")

        of = check_picture_of(d.pop("of"))

        picture = cls(
            url=url,
            expires_in=expires_in,
            of=of,
        )

        picture.additional_properties = d
        return picture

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
