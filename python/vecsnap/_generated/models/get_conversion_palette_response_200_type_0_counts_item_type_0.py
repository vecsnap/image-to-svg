from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_palette_response_200_type_0_counts_item_type_0_mapping import (
        GetConversionPaletteResponse200Type0CountsItemType0Mapping,
    )


T = TypeVar("T", bound="GetConversionPaletteResponse200Type0CountsItemType0")


@_attrs_define
class GetConversionPaletteResponse200Type0CountsItemType0:
    """
    Attributes:
        asked (int):
        count (int): The colors the preview reached: at most `asked`.
        colors (list[str]): Largest first.
        mapping (GetConversionPaletteResponse200Type0CountsItemType0Mapping): `{"#key": "#color"}`: each key of the
            result's table merged (identity pairs left out).
    """

    asked: int
    count: int
    colors: list[str]
    mapping: GetConversionPaletteResponse200Type0CountsItemType0Mapping
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asked = self.asked

        count = self.count

        colors = self.colors

        mapping = self.mapping.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "asked": asked,
                "count": count,
                "colors": colors,
                "mapping": mapping,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_palette_response_200_type_0_counts_item_type_0_mapping import (
            GetConversionPaletteResponse200Type0CountsItemType0Mapping,
        )

        d = dict(src_dict)
        asked = d.pop("asked")

        count = d.pop("count")

        colors = cast(list[str], d.pop("colors"))

        mapping = GetConversionPaletteResponse200Type0CountsItemType0Mapping.from_dict(
            d.pop("mapping")
        )

        get_conversion_palette_response_200_type_0_counts_item_type_0 = cls(
            asked=asked,
            count=count,
            colors=colors,
            mapping=mapping,
        )

        get_conversion_palette_response_200_type_0_counts_item_type_0.additional_properties = d
        return get_conversion_palette_response_200_type_0_counts_item_type_0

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
