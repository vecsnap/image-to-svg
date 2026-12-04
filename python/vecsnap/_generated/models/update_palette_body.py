from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="UpdatePaletteBody")


@_attrs_define
class UpdatePaletteBody:
    """
    Attributes:
        name (str): Trimmed.
        colors (list[str]): `#rrggbb`, either case; a repeated one is kept once.
    """

    name: str
    colors: list[str]

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        colors = self.colors

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "colors": colors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        colors = cast(list[str], d.pop("colors"))

        update_palette_body = cls(
            name=name,
            colors=colors,
        )

        return update_palette_body
