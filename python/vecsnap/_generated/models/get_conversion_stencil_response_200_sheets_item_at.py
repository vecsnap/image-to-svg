from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="GetConversionStencilResponse200SheetsItemAt")


@_attrs_define
class GetConversionStencilResponse200SheetsItemAt:
    """
    Attributes:
        left (float): Millimeters from the file's left edge.
        top (float): Millimeters from the file's top edge.
    """

    left: float
    top: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        left = self.left

        top = self.top

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "left": left,
                "top": top,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        left = d.pop("left")

        top = d.pop("top")

        get_conversion_stencil_response_200_sheets_item_at = cls(
            left=left,
            top=top,
        )

        get_conversion_stencil_response_200_sheets_item_at.additional_properties = d
        return get_conversion_stencil_response_200_sheets_item_at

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
