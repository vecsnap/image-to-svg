from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_shapes_response_200_alike_item import (
        GetConversionShapesResponse200AlikeItem,
    )
    from ..models.get_conversion_shapes_response_200_rows_item import (
        GetConversionShapesResponse200RowsItem,
    )


T = TypeVar("T", bound="GetConversionShapesResponse200")


@_attrs_define
class GetConversionShapesResponse200:
    """
    Attributes:
        format_ (str):
        width (float): The file's own units (its viewBox): what a row's `box` is in.
        height (float):
        rows (list[GetConversionShapesResponse200RowsItem]):
        alike (list[GetConversionShapesResponse200AlikeItem]): Colors that look alike, each a merge a revision can take.
        knockout (bool): Whether the edit `knockout` (the background's color cut out of the whole drawing, so its gaps
            turn transparent) would cut something here.
        picture (str): The ID picture: every pixel's color − 1 is the shape on top there (`#000001` is shape 0).
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
    """

    format_: str
    width: float
    height: float
    rows: list[GetConversionShapesResponse200RowsItem]
    alike: list[GetConversionShapesResponse200AlikeItem]
    knockout: bool
    picture: str
    expires_in: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        format_ = self.format_

        width = self.width

        height = self.height

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        alike = []
        for alike_item_data in self.alike:
            alike_item = alike_item_data.to_dict()
            alike.append(alike_item)

        knockout = self.knockout

        picture = self.picture

        expires_in = self.expires_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "format": format_,
                "width": width,
                "height": height,
                "rows": rows,
                "alike": alike,
                "knockout": knockout,
                "picture": picture,
                "expiresIn": expires_in,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_shapes_response_200_alike_item import (
            GetConversionShapesResponse200AlikeItem,
        )
        from ..models.get_conversion_shapes_response_200_rows_item import (
            GetConversionShapesResponse200RowsItem,
        )

        d = dict(src_dict)
        format_ = d.pop("format")

        width = d.pop("width")

        height = d.pop("height")

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = GetConversionShapesResponse200RowsItem.from_dict(rows_item_data)

            rows.append(rows_item)

        alike = []
        _alike = d.pop("alike")
        for alike_item_data in _alike:
            alike_item = GetConversionShapesResponse200AlikeItem.from_dict(
                alike_item_data
            )

            alike.append(alike_item)

        knockout = d.pop("knockout")

        picture = d.pop("picture")

        expires_in = d.pop("expiresIn")

        get_conversion_shapes_response_200 = cls(
            format_=format_,
            width=width,
            height=height,
            rows=rows,
            alike=alike,
            knockout=knockout,
            picture=picture,
            expires_in=expires_in,
        )

        get_conversion_shapes_response_200.additional_properties = d
        return get_conversion_shapes_response_200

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
