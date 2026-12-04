from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_tiles_response_200_tiles_item import (
        GetConversionTilesResponse200TilesItem,
    )


T = TypeVar("T", bound="GetConversionTilesResponse200")


@_attrs_define
class GetConversionTilesResponse200:
    """
    Attributes:
        layer (str):
        level (int):
        variant (None | UUID):
        palette (int | None):
        tiles (list[GetConversionTilesResponse200TilesItem]):
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
    """

    layer: str
    level: int
    variant: None | UUID
    palette: int | None
    tiles: list[GetConversionTilesResponse200TilesItem]
    expires_in: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        layer = self.layer

        level = self.level

        variant: None | str
        if isinstance(self.variant, UUID):
            variant = str(self.variant)
        else:
            variant = self.variant

        palette: int | None
        palette = self.palette

        tiles = []
        for tiles_item_data in self.tiles:
            tiles_item = tiles_item_data.to_dict()
            tiles.append(tiles_item)

        expires_in = self.expires_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "layer": layer,
                "level": level,
                "variant": variant,
                "palette": palette,
                "tiles": tiles,
                "expiresIn": expires_in,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_tiles_response_200_tiles_item import (
            GetConversionTilesResponse200TilesItem,
        )

        d = dict(src_dict)
        layer = d.pop("layer")

        level = d.pop("level")

        def _parse_variant(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_type_0 = UUID(data)

                return variant_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        variant = _parse_variant(d.pop("variant"))

        def _parse_palette(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        palette = _parse_palette(d.pop("palette"))

        tiles = []
        _tiles = d.pop("tiles")
        for tiles_item_data in _tiles:
            tiles_item = GetConversionTilesResponse200TilesItem.from_dict(
                tiles_item_data
            )

            tiles.append(tiles_item)

        expires_in = d.pop("expiresIn")

        get_conversion_tiles_response_200 = cls(
            layer=layer,
            level=level,
            variant=variant,
            palette=palette,
            tiles=tiles,
            expires_in=expires_in,
        )

        get_conversion_tiles_response_200.additional_properties = d
        return get_conversion_tiles_response_200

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
