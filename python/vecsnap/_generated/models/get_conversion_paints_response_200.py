from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_paints_response_200_paints_item import (
        GetConversionPaintsResponse200PaintsItem,
    )


T = TypeVar("T", bound="GetConversionPaintsResponse200")


@_attrs_define
class GetConversionPaintsResponse200:
    """
    Attributes:
        width (int):
        height (int):
        ground (None | str):
        ground_area (float): The share of the frame the ground shows through.
        paints (list[GetConversionPaintsResponse200PaintsItem]): In INDEX order.
        map_ (str): `paints.bin`, zlib-compressed.
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
    """

    width: int
    height: int
    ground: None | str
    ground_area: float
    paints: list[GetConversionPaintsResponse200PaintsItem]
    map_: str
    expires_in: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        width = self.width

        height = self.height

        ground: None | str
        ground = self.ground

        ground_area = self.ground_area

        paints = []
        for paints_item_data in self.paints:
            paints_item = paints_item_data.to_dict()
            paints.append(paints_item)

        map_ = self.map_

        expires_in = self.expires_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "width": width,
                "height": height,
                "ground": ground,
                "groundArea": ground_area,
                "paints": paints,
                "map": map_,
                "expiresIn": expires_in,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_paints_response_200_paints_item import (
            GetConversionPaintsResponse200PaintsItem,
        )

        d = dict(src_dict)
        width = d.pop("width")

        height = d.pop("height")

        def _parse_ground(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ground = _parse_ground(d.pop("ground"))

        ground_area = d.pop("groundArea")

        paints = []
        _paints = d.pop("paints")
        for paints_item_data in _paints:
            paints_item = GetConversionPaintsResponse200PaintsItem.from_dict(
                paints_item_data
            )

            paints.append(paints_item)

        map_ = d.pop("map")

        expires_in = d.pop("expiresIn")

        get_conversion_paints_response_200 = cls(
            width=width,
            height=height,
            ground=ground,
            ground_area=ground_area,
            paints=paints,
            map_=map_,
            expires_in=expires_in,
        )

        get_conversion_paints_response_200.additional_properties = d
        return get_conversion_paints_response_200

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
