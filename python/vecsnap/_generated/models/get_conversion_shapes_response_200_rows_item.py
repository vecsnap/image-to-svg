from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="GetConversionShapesResponse200RowsItem")


@_attrs_define
class GetConversionShapesResponse200RowsItem:
    """
    Attributes:
        index (int): From 0 in the engine's order, the kept ground first when the file draws it. Not a stacking rank.
        shape (int): The same shape in a revision's numbering (the Document's, the ground kept): what an edit names.
        drawn (bool): False for a shape the revision hides or merges away: its row is kept, it covers no pixel.
        kind (str): What the shape is, as the engine reads it (an OPEN set).
        ground (bool):
        points (int): Its anchor points: the rows sum to the facts' `anchor_points`.
        paint (None | str): Its flat paint; null for a gradient.
        box (list[float]): `[x0, y0, x1, y1]` in the file's units.
        neighbors (list[int]): The shapes it touches in the ID picture, ascending; each lists it back.
        tidy (None | str): A fix the engine offers for it: `speck` (too small to see: hide it) or `circle` (drawn as a
            path: round it); null for none (an OPEN set).
    """

    index: int
    shape: int
    drawn: bool
    kind: str
    ground: bool
    points: int
    paint: None | str
    box: list[float]
    neighbors: list[int]
    tidy: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        shape = self.shape

        drawn = self.drawn

        kind = self.kind

        ground = self.ground

        points = self.points

        paint: None | str
        paint = self.paint

        box = []
        for box_item_data in self.box:
            box_item: float
            box_item = box_item_data
            box.append(box_item)

        neighbors = self.neighbors

        tidy: None | str
        tidy = self.tidy

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "shape": shape,
                "drawn": drawn,
                "kind": kind,
                "ground": ground,
                "points": points,
                "paint": paint,
                "box": box,
                "neighbors": neighbors,
                "tidy": tidy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        index = d.pop("index")

        shape = d.pop("shape")

        drawn = d.pop("drawn")

        kind = d.pop("kind")

        ground = d.pop("ground")

        points = d.pop("points")

        def _parse_paint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        paint = _parse_paint(d.pop("paint"))

        box = []
        _box = d.pop("box")
        for box_item_data in _box:

            def _parse_box_item(data: object) -> float:
                return cast(float, data)

            box_item = _parse_box_item(box_item_data)

            box.append(box_item)

        neighbors = cast(list[int], d.pop("neighbors"))

        def _parse_tidy(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tidy = _parse_tidy(d.pop("tidy"))

        get_conversion_shapes_response_200_rows_item = cls(
            index=index,
            shape=shape,
            drawn=drawn,
            kind=kind,
            ground=ground,
            points=points,
            paint=paint,
            box=box,
            neighbors=neighbors,
            tidy=tidy,
        )

        get_conversion_shapes_response_200_rows_item.additional_properties = d
        return get_conversion_shapes_response_200_rows_item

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
