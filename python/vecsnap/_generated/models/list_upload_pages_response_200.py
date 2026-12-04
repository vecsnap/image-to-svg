from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.list_upload_pages_response_200_pages_item import (
        ListUploadPagesResponse200PagesItem,
    )


T = TypeVar("T", bound="ListUploadPagesResponse200")


@_attrs_define
class ListUploadPagesResponse200:
    """
    Attributes:
        count (int): How many pages the PDF has.
        first (int):
        pages (list[ListUploadPagesResponse200PagesItem]):
    """

    count: int
    first: int
    pages: list[ListUploadPagesResponse200PagesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        first = self.first

        pages = []
        for pages_item_data in self.pages:
            pages_item = pages_item_data.to_dict()
            pages.append(pages_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "first": first,
                "pages": pages,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.list_upload_pages_response_200_pages_item import (
            ListUploadPagesResponse200PagesItem,
        )

        d = dict(src_dict)
        count = d.pop("count")

        first = d.pop("first")

        pages = []
        _pages = d.pop("pages")
        for pages_item_data in _pages:
            pages_item = ListUploadPagesResponse200PagesItem.from_dict(pages_item_data)

            pages.append(pages_item)

        list_upload_pages_response_200 = cls(
            count=count,
            first=first,
            pages=pages,
        )

        list_upload_pages_response_200.additional_properties = d
        return list_upload_pages_response_200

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
