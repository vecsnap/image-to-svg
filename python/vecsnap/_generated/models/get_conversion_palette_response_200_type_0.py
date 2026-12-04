from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_palette_response_200_type_0_counts_item_type_0 import (
        GetConversionPaletteResponse200Type0CountsItemType0,
    )
    from ..models.get_conversion_palette_response_200_type_0_counts_item_type_1 import (
        GetConversionPaletteResponse200Type0CountsItemType1,
    )


T = TypeVar("T", bound="GetConversionPaletteResponse200Type0")


@_attrs_define
class GetConversionPaletteResponse200Type0:
    """
    Attributes:
        counts (list[GetConversionPaletteResponse200Type0CountsItemType0 |
            GetConversionPaletteResponse200Type0CountsItemType1]):
    """

    counts: list[
        GetConversionPaletteResponse200Type0CountsItemType0
        | GetConversionPaletteResponse200Type0CountsItemType1
    ]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_conversion_palette_response_200_type_0_counts_item_type_0 import (
            GetConversionPaletteResponse200Type0CountsItemType0,
        )

        counts = []
        for counts_item_data in self.counts:
            counts_item: dict[str, Any]
            if isinstance(
                counts_item_data, GetConversionPaletteResponse200Type0CountsItemType0
            ):
                counts_item = counts_item_data.to_dict()
            else:
                counts_item = counts_item_data.to_dict()

            counts.append(counts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "counts": counts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_palette_response_200_type_0_counts_item_type_0 import (
            GetConversionPaletteResponse200Type0CountsItemType0,
        )
        from ..models.get_conversion_palette_response_200_type_0_counts_item_type_1 import (
            GetConversionPaletteResponse200Type0CountsItemType1,
        )

        d = dict(src_dict)
        counts = []
        _counts = d.pop("counts")
        for counts_item_data in _counts:

            def _parse_counts_item(
                data: object,
            ) -> (
                GetConversionPaletteResponse200Type0CountsItemType0
                | GetConversionPaletteResponse200Type0CountsItemType1
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    counts_item_type_0 = (
                        GetConversionPaletteResponse200Type0CountsItemType0.from_dict(
                            data
                        )
                    )

                    return counts_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                counts_item_type_1 = (
                    GetConversionPaletteResponse200Type0CountsItemType1.from_dict(data)
                )

                return counts_item_type_1

            counts_item = _parse_counts_item(counts_item_data)

            counts.append(counts_item)

        get_conversion_palette_response_200_type_0 = cls(
            counts=counts,
        )

        get_conversion_palette_response_200_type_0.additional_properties = d
        return get_conversion_palette_response_200_type_0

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
