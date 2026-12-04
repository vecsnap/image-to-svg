from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CleanOptions")


@_attrs_define
class CleanOptions:
    """A Clean's settings (`tool: clean`), each the engine's step: `{}` for the defaults. Two Cleans share a cached result
    only with the same settings.

        Attributes:
            max_move (float | Unset): Max move: How far any outline may move. Nothing is drawn again. In px. Default 0.5.
            background (bool | Unset): Background: Finds a page-sized box, so you can drop it. Default true.
            circles (bool | Unset): Circles: Round shapes become true circles. Default true.
            rectangles (bool | Unset): Rectangles: Boxes become true rectangles. Default true.
            fewer_points (bool | Unset): Fewer points: Redraws each outline with fewer points. Default true.
            join_colors (bool | Unset): Join colors: Touching shapes of one color become one. Default true.
            specks (bool | Unset): Specks: Removes tiny dots. Default false.
            hidden_shapes (bool | Unset): Hidden shapes: Removes shapes that never show. Default true.
            max_colors (int | Unset): Colors: Keeps at most this many colors. 0: All. Default 0.
            every_outline (bool | Unset): Every outline: Also redraws the longest ones. Slow on big files. Default false.
                Costs far more compute on a large file: a plan's (`paid_option`).
    """

    max_move: float | Unset = UNSET
    background: bool | Unset = UNSET
    circles: bool | Unset = UNSET
    rectangles: bool | Unset = UNSET
    fewer_points: bool | Unset = UNSET
    join_colors: bool | Unset = UNSET
    specks: bool | Unset = UNSET
    hidden_shapes: bool | Unset = UNSET
    max_colors: int | Unset = UNSET
    every_outline: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_move = self.max_move

        background = self.background

        circles = self.circles

        rectangles = self.rectangles

        fewer_points = self.fewer_points

        join_colors = self.join_colors

        specks = self.specks

        hidden_shapes = self.hidden_shapes

        max_colors = self.max_colors

        every_outline = self.every_outline

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_move is not UNSET:
            field_dict["maxMove"] = max_move
        if background is not UNSET:
            field_dict["background"] = background
        if circles is not UNSET:
            field_dict["circles"] = circles
        if rectangles is not UNSET:
            field_dict["rectangles"] = rectangles
        if fewer_points is not UNSET:
            field_dict["fewerPoints"] = fewer_points
        if join_colors is not UNSET:
            field_dict["joinColors"] = join_colors
        if specks is not UNSET:
            field_dict["specks"] = specks
        if hidden_shapes is not UNSET:
            field_dict["hiddenShapes"] = hidden_shapes
        if max_colors is not UNSET:
            field_dict["maxColors"] = max_colors
        if every_outline is not UNSET:
            field_dict["everyOutline"] = every_outline

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        max_move = d.pop("maxMove", UNSET)

        background = d.pop("background", UNSET)

        circles = d.pop("circles", UNSET)

        rectangles = d.pop("rectangles", UNSET)

        fewer_points = d.pop("fewerPoints", UNSET)

        join_colors = d.pop("joinColors", UNSET)

        specks = d.pop("specks", UNSET)

        hidden_shapes = d.pop("hiddenShapes", UNSET)

        max_colors = d.pop("maxColors", UNSET)

        every_outline = d.pop("everyOutline", UNSET)

        clean_options = cls(
            max_move=max_move,
            background=background,
            circles=circles,
            rectangles=rectangles,
            fewer_points=fewer_points,
            join_colors=join_colors,
            specks=specks,
            hidden_shapes=hidden_shapes,
            max_colors=max_colors,
            every_outline=every_outline,
        )

        clean_options.additional_properties = d
        return clean_options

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
