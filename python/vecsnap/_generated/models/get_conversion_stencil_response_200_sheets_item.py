from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_stencil_response_200_sheets_item_at import (
        GetConversionStencilResponse200SheetsItemAt,
    )


T = TypeVar("T", bound="GetConversionStencilResponse200SheetsItem")


@_attrs_define
class GetConversionStencilResponse200SheetsItem:
    """
    Attributes:
        color (str): The paint it is for, and the color it is drawn in.
        at (GetConversionStencilResponse200SheetsItemAt):
        islands (int):
        bridges (int):
        removed (int):
    """

    color: str
    at: GetConversionStencilResponse200SheetsItemAt
    islands: int
    bridges: int
    removed: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        color = self.color

        at = self.at.to_dict()

        islands = self.islands

        bridges = self.bridges

        removed = self.removed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "color": color,
                "at": at,
                "islands": islands,
                "bridges": bridges,
                "removed": removed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_stencil_response_200_sheets_item_at import (
            GetConversionStencilResponse200SheetsItemAt,
        )

        d = dict(src_dict)
        color = d.pop("color")

        at = GetConversionStencilResponse200SheetsItemAt.from_dict(d.pop("at"))

        islands = d.pop("islands")

        bridges = d.pop("bridges")

        removed = d.pop("removed")

        get_conversion_stencil_response_200_sheets_item = cls(
            color=color,
            at=at,
            islands=islands,
            bridges=bridges,
            removed=removed,
        )

        get_conversion_stencil_response_200_sheets_item.additional_properties = d
        return get_conversion_stencil_response_200_sheets_item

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
