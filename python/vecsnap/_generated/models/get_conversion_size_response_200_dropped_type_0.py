from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="GetConversionSizeResponse200DroppedType0")


@_attrs_define
class GetConversionSizeResponse200DroppedType0:
    """
    Attributes:
        width (float): Millimeters across. 0 only of `lines` that all run straight up and down, which no `width` can
            scale.
        height (float): Millimeters down. 0 only of `lines` that all run straight across.
        left (float): Where it starts across its picture's frame, from the left, in millimeters.
        top (float): Where it starts down its picture's frame, from the top, in millimeters.
        frame_width (float): Its picture's frame across, in millimeters.
        frame_height (float): Its picture's frame down, in millimeters.
    """

    width: float
    height: float
    left: float
    top: float
    frame_width: float
    frame_height: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        width = self.width

        height = self.height

        left = self.left

        top = self.top

        frame_width = self.frame_width

        frame_height = self.frame_height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "width": width,
                "height": height,
                "left": left,
                "top": top,
                "frameWidth": frame_width,
                "frameHeight": frame_height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        width = d.pop("width")

        height = d.pop("height")

        left = d.pop("left")

        top = d.pop("top")

        frame_width = d.pop("frameWidth")

        frame_height = d.pop("frameHeight")

        get_conversion_size_response_200_dropped_type_0 = cls(
            width=width,
            height=height,
            left=left,
            top=top,
            frame_width=frame_width,
            frame_height=frame_height,
        )

        get_conversion_size_response_200_dropped_type_0.additional_properties = d
        return get_conversion_size_response_200_dropped_type_0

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
