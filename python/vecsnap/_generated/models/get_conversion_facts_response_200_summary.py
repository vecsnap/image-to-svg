from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="GetConversionFactsResponse200Summary")


@_attrs_define
class GetConversionFactsResponse200Summary:
    """
    Attributes:
        anchor_points (int):
        circles (int):
        rects (int):
        rings (int):
        paths (int):
        strokes (int):
        uses (int):
        definitions (int):
        elements (int):
        words (list[str]): The words kept as text.
        colors (int):
        gradients (int):
    """

    anchor_points: int
    circles: int
    rects: int
    rings: int
    paths: int
    strokes: int
    uses: int
    definitions: int
    elements: int
    words: list[str]
    colors: int
    gradients: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        anchor_points = self.anchor_points

        circles = self.circles

        rects = self.rects

        rings = self.rings

        paths = self.paths

        strokes = self.strokes

        uses = self.uses

        definitions = self.definitions

        elements = self.elements

        words = self.words

        colors = self.colors

        gradients = self.gradients

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "anchor_points": anchor_points,
                "circles": circles,
                "rects": rects,
                "rings": rings,
                "paths": paths,
                "strokes": strokes,
                "uses": uses,
                "definitions": definitions,
                "elements": elements,
                "words": words,
                "colors": colors,
                "gradients": gradients,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        anchor_points = d.pop("anchor_points")

        circles = d.pop("circles")

        rects = d.pop("rects")

        rings = d.pop("rings")

        paths = d.pop("paths")

        strokes = d.pop("strokes")

        uses = d.pop("uses")

        definitions = d.pop("definitions")

        elements = d.pop("elements")

        words = cast(list[str], d.pop("words"))

        colors = d.pop("colors")

        gradients = d.pop("gradients")

        get_conversion_facts_response_200_summary = cls(
            anchor_points=anchor_points,
            circles=circles,
            rects=rects,
            rings=rings,
            paths=paths,
            strokes=strokes,
            uses=uses,
            definitions=definitions,
            elements=elements,
            words=words,
            colors=colors,
            gradients=gradients,
        )

        get_conversion_facts_response_200_summary.additional_properties = d
        return get_conversion_facts_response_200_summary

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
