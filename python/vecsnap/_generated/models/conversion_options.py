from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.conversion_options_line_ends import (
    ConversionOptionsLineEnds,
    check_conversion_options_line_ends,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConversionOptions")


@_attrs_define
class ConversionOptions:
    """Optional choices about this image beside its preset. `{}` for none. Two conversions share a cached result only with
    the same options. Not offered yet: `merge` (a redraw that merges two colors is not offered yet; merge them in the
    Colors tab, or ask for fewer colors).

        Attributes:
            max_colors (int | Unset): Redraw with at most this many colors, the ground included (2 to 24).
            line_ends (ConversionOptionsLineEnds | Unset): With the `centerline` preset only (single lines): `flat` ends a
                line flat where the drawing's ink ends flat, for a laser, a blade or a screen; `round`, the default, every end
                as a pen draws it. Another preset: 400 `invalid_options`.
    """

    max_colors: int | Unset = UNSET
    line_ends: ConversionOptionsLineEnds | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_colors = self.max_colors

        line_ends: str | Unset = UNSET
        if not isinstance(self.line_ends, Unset):
            line_ends = self.line_ends

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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
        line_ends: ConversionOptionsLineEnds | Unset
        if isinstance(_line_ends, Unset):
            line_ends = UNSET
        else:
            line_ends = check_conversion_options_line_ends(_line_ends)

        conversion_options = cls(
            max_colors=max_colors,
            line_ends=line_ends,
        )

        conversion_options.additional_properties = d
        return conversion_options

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
