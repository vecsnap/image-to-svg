from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListConversionVariantsResponse200DataItemEditsItem")


@_attrs_define
class ListConversionVariantsResponse200DataItemEditsItem:
    """
    Attributes:
        op (str): The edit: today one of hide, duplicate, place, simplify, round, point, corner, add_point,
            delete_point, fillet, merge, arrange, paint, subtract, intersect, exclude, flip, offset, outline, stretch,
            align, weight, crop, silhouette. More may come: read an op you do not know as an edit you do not show.
        shape (int | Unset): The shape's `index` in the Shapes table of a web file that KEEPS its background (`web` or
            `web-background`): one numbering per result, the background 0 when there is one. Absent on an edit of the whole
            drawing (today crop), which carries `box` instead.
        box (list[float] | Unset): An edit of the whole drawing's box, `[x0, y0, x1, y1]` in the file's units as drawn
            before it (a crop: the canvas becomes this box).
    """

    op: str
    shape: int | Unset = UNSET
    box: list[float] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        op = self.op

        shape = self.shape

        box: list[float] | Unset = UNSET
        if not isinstance(self.box, Unset):
            box = []
            for box_item_data in self.box:
                box_item: float
                box_item = box_item_data
                box.append(box_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "op": op,
            }
        )
        if shape is not UNSET:
            field_dict["shape"] = shape
        if box is not UNSET:
            field_dict["box"] = box

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        op = d.pop("op")

        shape = d.pop("shape", UNSET)

        _box = d.pop("box", UNSET)
        box: list[float] | Unset = UNSET
        if _box is not UNSET:
            box = []
            for box_item_data in _box:

                def _parse_box_item(data: object) -> float:
                    return cast(float, data)

                box_item = _parse_box_item(box_item_data)

                box.append(box_item)

        list_conversion_variants_response_200_data_item_edits_item = cls(
            op=op,
            shape=shape,
            box=box,
        )

        list_conversion_variants_response_200_data_item_edits_item.additional_properties = d
        return list_conversion_variants_response_200_data_item_edits_item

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
