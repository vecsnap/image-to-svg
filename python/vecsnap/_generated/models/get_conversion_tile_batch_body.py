from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_tile_batch_body_asks_item import (
        GetConversionTileBatchBodyAsksItem,
    )


T = TypeVar("T", bound="GetConversionTileBatchBody")


@_attrs_define
class GetConversionTileBatchBody:
    """
    Attributes:
        asks (list[GetConversionTileBatchBodyAsksItem]):
    """

    asks: list[GetConversionTileBatchBodyAsksItem]

    def to_dict(self) -> dict[str, Any]:
        asks = []
        for asks_item_data in self.asks:
            asks_item = asks_item_data.to_dict()
            asks.append(asks_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "asks": asks,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_tile_batch_body_asks_item import (
            GetConversionTileBatchBodyAsksItem,
        )

        d = dict(src_dict)
        asks = []
        _asks = d.pop("asks")
        for asks_item_data in _asks:
            asks_item = GetConversionTileBatchBodyAsksItem.from_dict(asks_item_data)

            asks.append(asks_item)

        get_conversion_tile_batch_body = cls(
            asks=asks,
        )

        return get_conversion_tile_batch_body
