from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.create_image_conversion_body_options_line_ends import (
    CreateImageConversionBodyOptionsLineEnds,
    check_create_image_conversion_body_options_line_ends,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateImageConversionBodyOptions")


@_attrs_define
class CreateImageConversionBodyOptions:
    """Optional choices about this image beside its preset. `{}` for none. Two conversions share a cached result only with
    the same options. Not offered yet: `merge` (a redraw that merges two colors is not offered yet; merge them in the
    Colors tab, or ask for fewer colors).

        Attributes:
            max_colors (int | Unset): Redraw with at most this many colors, the ground included (2 to 24).
            line_ends (CreateImageConversionBodyOptionsLineEnds | Unset): With the `centerline` preset only (single lines):
                `flat` ends a line flat where the drawing's ink ends flat, for a laser, a blade or a screen; `round`, the
                default, every end as a pen draws it. Another preset: 400 `invalid_options`.
    """

    max_colors: int | Unset = UNSET
    line_ends: CreateImageConversionBodyOptionsLineEnds | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        max_colors = self.max_colors

        line_ends: str | Unset = UNSET
        if not isinstance(self.line_ends, Unset):
            line_ends = self.line_ends

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if max_colors is not UNSET:
            field_dict["maxColors"] = max_colors
        if line_ends is not UNSET:
            field_dict["lineEnds"] = line_ends

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        max_colors = d.pop("maxColors", UNSET)

        _line_ends = d.pop("lineEnds", UNSET)
        line_ends: CreateImageConversionBodyOptionsLineEnds | Unset
        if isinstance(_line_ends, Unset):
            line_ends = UNSET
        else:
            line_ends = check_create_image_conversion_body_options_line_ends(_line_ends)

        create_image_conversion_body_options = cls(
            max_colors=max_colors,
            line_ends=line_ends,
        )

        return create_image_conversion_body_options
