from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetConversionTileBatchBodyAsksItem")


@_attrs_define
class GetConversionTileBatchBodyAsksItem:
    """
    Attributes:
        layer (str): `outline` or `outline-2x` (the anchor-point view drawn for a 1× or 2× screen), `plot` (what a
            machine draws), a web file's id, or `ids-{format}` (that web file's Shapes ID picture, GET
            /conversions/{id}/shapes).
        level (int):
        tiles (list[list[int]]):
        variant (None | Unset | UUID): A revision of the result: a web file's tiles, or its Shapes ID picture's, under
            its edits and colors (never the outline's).
        palette (int | None | Unset): A redraw's preview count (GET /conversions/{id}/palette): a web file's tiles with
            the drawing merged into its colors. Never with `variant`.
    """

    layer: str
    level: int
    tiles: list[list[int]]
    variant: None | Unset | UUID = UNSET
    palette: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        layer = self.layer

        level = self.level

        tiles = []
        for tiles_item_data in self.tiles:
            tiles_item = []
            for tiles_item_item_data in tiles_item_data:
                tiles_item_item: int
                tiles_item_item = tiles_item_item_data
                tiles_item.append(tiles_item_item)

            tiles.append(tiles_item)

        variant: None | str | Unset
        if isinstance(self.variant, Unset):
            variant = UNSET
        elif isinstance(self.variant, UUID):
            variant = str(self.variant)
        else:
            variant = self.variant

        palette: int | None | Unset
        if isinstance(self.palette, Unset):
            palette = UNSET
        else:
            palette = self.palette

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "layer": layer,
                "level": level,
                "tiles": tiles,
            }
        )
        if variant is not UNSET:
            field_dict["variant"] = variant
        if palette is not UNSET:
            field_dict["palette"] = palette

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        layer = d.pop("layer")

        level = d.pop("level")

        tiles = []
        _tiles = d.pop("tiles")
        for tiles_item_data in _tiles:
            tiles_item = []
            _tiles_item = tiles_item_data
            for tiles_item_item_data in _tiles_item:

                def _parse_tiles_item_item(data: object) -> int:
                    return cast(int, data)

                tiles_item_item = _parse_tiles_item_item(tiles_item_item_data)

                tiles_item.append(tiles_item_item)

            tiles.append(tiles_item)

        def _parse_variant(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_type_0 = UUID(data)

                return variant_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        variant = _parse_variant(d.pop("variant", UNSET))

        def _parse_palette(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        palette = _parse_palette(d.pop("palette", UNSET))

        get_conversion_tile_batch_body_asks_item = cls(
            layer=layer,
            level=level,
            tiles=tiles,
            variant=variant,
            palette=palette,
        )

        return get_conversion_tile_batch_body_asks_item
