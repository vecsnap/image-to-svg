from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_shapes_response_200_alike_item_colors import (
        GetConversionShapesResponse200AlikeItemColors,
    )


T = TypeVar("T", bound="GetConversionShapesResponse200AlikeItem")


@_attrs_define
class GetConversionShapesResponse200AlikeItem:
    """
    Attributes:
        from_ (str): A color as seen, an eye's same as `into` (ΔE76 under 3).
        into (str): The color it folds into, the more painted one.
        colors (GetConversionShapesResponse200AlikeItemColors): The merge as a revision's colors: each ORIGINAL key now
            seen as `from`, to `into`.
    """

    from_: str
    into: str
    colors: GetConversionShapesResponse200AlikeItemColors
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        into = self.into

        colors = self.colors.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from": from_,
                "into": into,
                "colors": colors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_shapes_response_200_alike_item_colors import (
            GetConversionShapesResponse200AlikeItemColors,
        )

        d = dict(src_dict)
        from_ = d.pop("from")

        into = d.pop("into")

        colors = GetConversionShapesResponse200AlikeItemColors.from_dict(
            d.pop("colors")
        )

        get_conversion_shapes_response_200_alike_item = cls(
            from_=from_,
            into=into,
            colors=colors,
        )

        get_conversion_shapes_response_200_alike_item.additional_properties = d
        return get_conversion_shapes_response_200_alike_item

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
