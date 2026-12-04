from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_tile_batch_response_200_asks_item import (
        GetConversionTileBatchResponse200AsksItem,
    )


T = TypeVar("T", bound="GetConversionTileBatchResponse200")


@_attrs_define
class GetConversionTileBatchResponse200:
    """
    Attributes:
        asks (list[GetConversionTileBatchResponse200AsksItem]):
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
    """

    asks: list[GetConversionTileBatchResponse200AsksItem]
    expires_in: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asks = []
        for asks_item_data in self.asks:
            asks_item = asks_item_data.to_dict()
            asks.append(asks_item)

        expires_in = self.expires_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "asks": asks,
                "expiresIn": expires_in,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_tile_batch_response_200_asks_item import (
            GetConversionTileBatchResponse200AsksItem,
        )

        d = dict(src_dict)
        asks = []
        _asks = d.pop("asks")
        for asks_item_data in _asks:
            asks_item = GetConversionTileBatchResponse200AsksItem.from_dict(
                asks_item_data
            )

            asks.append(asks_item)

        expires_in = d.pop("expiresIn")

        get_conversion_tile_batch_response_200 = cls(
            asks=asks,
            expires_in=expires_in,
        )

        get_conversion_tile_batch_response_200.additional_properties = d
        return get_conversion_tile_batch_response_200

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
