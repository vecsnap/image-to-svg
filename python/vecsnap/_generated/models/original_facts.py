from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.link import Link


T = TypeVar("T", bound="OriginalFacts")


@_attrs_define
class OriginalFacts:
    """What an uploaded SVG was: its anchor points, size and colors, and its points as data.

    Attributes:
        anchor_points (int): The upload's anchor points, counted as the result's are.
        file_size (int): The upload's size in bytes.
        colors (int): The upload's colors, counted as the result's facts count theirs.
        points (Link | None): Its anchor points and curve handles as data (JSON: `format`, `unit`, `anchor_points`,
            `anchors`, `handles`, `links`), in the frame of the original's picture (`GET /original`). Null when they were
            not stored. The link is short-lived: ask again for a fresh one.
    """

    anchor_points: int
    file_size: int
    colors: int
    points: Link | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.link import Link

        anchor_points = self.anchor_points

        file_size = self.file_size

        colors = self.colors

        points: dict[str, Any] | None
        if isinstance(self.points, Link):
            points = self.points.to_dict()
        else:
            points = self.points

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "anchorPoints": anchor_points,
                "fileSize": file_size,
                "colors": colors,
                "points": points,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.link import Link

        d = dict(src_dict)
        anchor_points = d.pop("anchorPoints")

        file_size = d.pop("fileSize")

        colors = d.pop("colors")

        def _parse_points(data: object) -> Link | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                points_type_0 = Link.from_dict(data)

                return points_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Link | None, data)

        points = _parse_points(d.pop("points"))

        original_facts = cls(
            anchor_points=anchor_points,
            file_size=file_size,
            colors=colors,
            points=points,
        )

        original_facts.additional_properties = d
        return original_facts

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
