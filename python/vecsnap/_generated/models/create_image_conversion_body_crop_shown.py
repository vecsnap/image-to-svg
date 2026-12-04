from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="CreateImageConversionBodyCropShown")


@_attrs_define
class CreateImageConversionBodyCropShown:
    """OPTIONAL, with `crop`: the size of the picture the box was drawn on, when `GET /conversions/{id}/original` gave a
    smaller one.

        Attributes:
            width (int):
            height (int):
    """

    width: int
    height: int

    def to_dict(self) -> dict[str, Any]:
        width = self.width

        height = self.height

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "width": width,
                "height": height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        width = d.pop("width")

        height = d.pop("height")

        create_image_conversion_body_crop_shown = cls(
            width=width,
            height=height,
        )

        return create_image_conversion_body_crop_shown
