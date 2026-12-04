from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="GetConversionPaletteResponse200Type0CountsItemType0Mapping")


@_attrs_define
class GetConversionPaletteResponse200Type0CountsItemType0Mapping:
    """`{"#key": "#color"}`: each key of the result's table merged (identity pairs left out)."""

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        get_conversion_palette_response_200_type_0_counts_item_type_0_mapping = cls()

        get_conversion_palette_response_200_type_0_counts_item_type_0_mapping.additional_properties = d
        return get_conversion_palette_response_200_type_0_counts_item_type_0_mapping

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
