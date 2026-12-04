from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.get_conversion_anchors_response_200_anchors_item_segment_type_0 import (
    GetConversionAnchorsResponse200AnchorsItemSegmentType0,
    check_get_conversion_anchors_response_200_anchors_item_segment_type_0,
)

T = TypeVar("T", bound="GetConversionAnchorsResponse200AnchorsItem")


@_attrs_define
class GetConversionAnchorsResponse200AnchorsItem:
    """
    Attributes:
        point (int): Its number: what every anchor edit of this shape names.
        x (float):
        y (float):
        corner (bool | None): Its sides turn there; null beside an arc.
        smooth (bool | None): Its tangents are continuous; null beside an arc.
        reach (float | None): The largest `fillet` radius there, or null where none fits.
        reach_exact (bool): Every radius up to `reach` fits (two straight sides).
        segment (GetConversionAnchorsResponse200AnchorsItemSegmentType0 | None): The segment leaving it; null at an open
            path's end.
        open_end (bool):
        next_ (int | None): The anchor its leaving segment ends at; null at an open path's end.
        prev (int | None): The anchor whose segment ends at it; null at an open path's end.
        mid (list[float] | None): Where `add_point` with `at` 0.5 puts its anchor: the middle of the segment leaving it,
            on the curve (file units). Null where `add_point` refuses (an open end, an arc too wide for one curve).
    """

    point: int
    x: float
    y: float
    corner: bool | None
    smooth: bool | None
    reach: float | None
    reach_exact: bool
    segment: GetConversionAnchorsResponse200AnchorsItemSegmentType0 | None
    open_end: bool
    next_: int | None
    prev: int | None
    mid: list[float] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        point = self.point

        x = self.x

        y = self.y

        corner: bool | None
        corner = self.corner

        smooth: bool | None
        smooth = self.smooth

        reach: float | None
        reach = self.reach

        reach_exact = self.reach_exact

        segment: None | str
        if isinstance(self.segment, str):
            segment = self.segment
        else:
            segment = self.segment

        open_end = self.open_end

        next_: int | None
        next_ = self.next_

        prev: int | None
        prev = self.prev

        mid: list[float] | None
        if isinstance(self.mid, list):
            mid = []
            for mid_type_0_item_data in self.mid:
                mid_type_0_item: float
                mid_type_0_item = mid_type_0_item_data
                mid.append(mid_type_0_item)

        else:
            mid = self.mid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "point": point,
                "x": x,
                "y": y,
                "corner": corner,
                "smooth": smooth,
                "reach": reach,
                "reachExact": reach_exact,
                "segment": segment,
                "openEnd": open_end,
                "next": next_,
                "prev": prev,
                "mid": mid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        point = d.pop("point")

        x = d.pop("x")

        y = d.pop("y")

        def _parse_corner(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        corner = _parse_corner(d.pop("corner"))

        def _parse_smooth(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        smooth = _parse_smooth(d.pop("smooth"))

        def _parse_reach(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        reach = _parse_reach(d.pop("reach"))

        reach_exact = d.pop("reachExact")

        def _parse_segment(
            data: object,
        ) -> GetConversionAnchorsResponse200AnchorsItemSegmentType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                segment_type_0 = check_get_conversion_anchors_response_200_anchors_item_segment_type_0(
                    data
                )

                return segment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetConversionAnchorsResponse200AnchorsItemSegmentType0 | None, data
            )

        segment = _parse_segment(d.pop("segment"))

        open_end = d.pop("openEnd")

        def _parse_next_(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        next_ = _parse_next_(d.pop("next"))

        def _parse_prev(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        prev = _parse_prev(d.pop("prev"))

        def _parse_mid(data: object) -> list[float] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                mid_type_0 = []
                _mid_type_0 = data
                for mid_type_0_item_data in _mid_type_0:

                    def _parse_mid_type_0_item(data: object) -> float:
                        return cast(float, data)

                    mid_type_0_item = _parse_mid_type_0_item(mid_type_0_item_data)

                    mid_type_0.append(mid_type_0_item)

                return mid_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None, data)

        mid = _parse_mid(d.pop("mid"))

        get_conversion_anchors_response_200_anchors_item = cls(
            point=point,
            x=x,
            y=y,
            corner=corner,
            smooth=smooth,
            reach=reach,
            reach_exact=reach_exact,
            segment=segment,
            open_end=open_end,
            next_=next_,
            prev=prev,
            mid=mid,
        )

        get_conversion_anchors_response_200_anchors_item.additional_properties = d
        return get_conversion_anchors_response_200_anchors_item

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
