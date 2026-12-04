from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ListUploadPagesResponse200PagesItem")


@_attrs_define
class ListUploadPagesResponse200PagesItem:
    """
    Attributes:
        page (int): The page's number, counted from 1.
        png (None | str): Its picture: a small PNG (its long side 256 px), base64. null for a page that could not be
            drawn.
    """

    page: int
    png: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        page = self.page

        png: None | str
        png = self.png

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "page": page,
                "png": png,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        page = d.pop("page")

        def _parse_png(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        png = _parse_png(d.pop("png"))

        list_upload_pages_response_200_pages_item = cls(
            page=page,
            png=png,
        )

        list_upload_pages_response_200_pages_item.additional_properties = d
        return list_upload_pages_response_200_pages_item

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
