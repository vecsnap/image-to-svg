from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="GetConversionShareResponse200ShareType0")


@_attrs_define
class GetConversionShareResponse200ShareType0:
    """
    Attributes:
        object_ (Literal['share']):
        code (str):  Example: k7Qm2xTa9pLw.
        url (str): The public page anyone with the link opens: `https://vecsnap.com/s/<code>`.
        live (bool): Whether the link opens now: not while its image is in Recently deleted, or no longer unlocked.
        show_original (bool): Whether the page shows the original beside the drawing.
        opens (int): Times the page was shown (counted by the page, never by a link preview's fetch).
        downloads (int): Times its file was downloaded from the page.
        created_at (datetime.datetime):
    """

    object_: Literal["share"]
    code: str
    url: str
    live: bool
    show_original: bool
    opens: int
    downloads: int
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        code = self.code

        url = self.url

        live = self.live

        show_original = self.show_original

        opens = self.opens

        downloads = self.downloads

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "code": code,
                "url": url,
                "live": live,
                "showOriginal": show_original,
                "opens": opens,
                "downloads": downloads,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["share"], d.pop("object"))
        if object_ != "share":
            raise ValueError(f"object must match const 'share', got '{object_}'")

        code = d.pop("code")

        url = d.pop("url")

        live = d.pop("live")

        show_original = d.pop("showOriginal")

        opens = d.pop("opens")

        downloads = d.pop("downloads")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        get_conversion_share_response_200_share_type_0 = cls(
            object_=object_,
            code=code,
            url=url,
            live=live,
            show_original=show_original,
            opens=opens,
            downloads=downloads,
            created_at=created_at,
        )

        get_conversion_share_response_200_share_type_0.additional_properties = d
        return get_conversion_share_response_200_share_type_0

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
