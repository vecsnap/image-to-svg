from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="CreateConversionBodyCrop")


@_attrs_define
class CreateConversionBodyCrop:
    """OPTIONAL: draw only this part of the upload: a new image, with its own unlock. Not of an SVG.

    Attributes:
        x (int): Whole pixels from the left of the file as opened: turned upright by its EXIF.
        y (int): Whole pixels from its top.
        width (int):
        height (int):
    """

    x: int
    y: int
    width: int
    height: int

    def to_dict(self) -> dict[str, Any]:
        x = self.x

        y = self.y

        width = self.width

        height = self.height

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "x": x,
                "y": y,
                "width": width,
                "height": height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        x = d.pop("x")

        y = d.pop("y")

        width = d.pop("width")

        height = d.pop("height")

        create_conversion_body_crop = cls(
            x=x,
            y=y,
            width=width,
            height=height,
        )

        return create_conversion_body_crop
