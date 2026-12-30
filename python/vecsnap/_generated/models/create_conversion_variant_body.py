from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_conversion_variant_body_colors import (
        CreateConversionVariantBodyColors,
    )


T = TypeVar("T", bound="CreateConversionVariantBody")


@_attrs_define
class CreateConversionVariantBody:
    """
    Attributes:
        colors (CreateConversionVariantBodyColors | Unset): `{"#old": "#new"}`, each `#rrggbb`.
        edits (Any | Unset): Shape edits, in order: a list of at most 1000 `{op, shape, …}` (a crop: `{op, box}`), at
            most 25 of them slow (simplify, fillet, merge, subtract, intersect, exclude, offset, outline, crop, silhouette,
            knockout).
    """

    colors: CreateConversionVariantBodyColors | Unset = UNSET
    edits: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        colors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.colors, Unset):
            colors = self.colors.to_dict()

        edits = self.edits

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if colors is not UNSET:
            field_dict["colors"] = colors
        if edits is not UNSET:
            field_dict["edits"] = edits

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_conversion_variant_body_colors import (
            CreateConversionVariantBodyColors,
        )

        d = dict(src_dict)
        _colors = d.pop("colors", UNSET)
        colors: CreateConversionVariantBodyColors | Unset
        if isinstance(_colors, Unset):
            colors = UNSET
        else:
            colors = CreateConversionVariantBodyColors.from_dict(_colors)

        edits = d.pop("edits", UNSET)

        create_conversion_variant_body = cls(
            colors=colors,
            edits=edits,
        )

        return create_conversion_variant_body
