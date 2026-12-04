from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.format_ import Format


T = TypeVar("T", bound="ConversionResult")


@_attrs_define
class ConversionResult:
    """What a completed conversion made, with the figures your code can check.

    Attributes:
        anchor_points (int | None): The anchor points of the web file, counted as Illustrator and Figma count them (a
            circle is 4; curve handles are not anchor points). Null for a result made before it was recorded.
        file_size (int | None): The default web file's size in bytes. Null when the result has no files.
        formats (list[Format]): Every file it offers. Empty for a result made before files were kept: convert it again.
    """

    anchor_points: int | None
    file_size: int | None
    formats: list[Format]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        anchor_points: int | None
        anchor_points = self.anchor_points

        file_size: int | None
        file_size = self.file_size

        formats = []
        for formats_item_data in self.formats:
            formats_item = formats_item_data.to_dict()
            formats.append(formats_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "anchorPoints": anchor_points,
                "fileSize": file_size,
                "formats": formats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.format_ import Format

        d = dict(src_dict)

        def _parse_anchor_points(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        anchor_points = _parse_anchor_points(d.pop("anchorPoints"))

        def _parse_file_size(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        file_size = _parse_file_size(d.pop("fileSize"))

        formats = []
        _formats = d.pop("formats")
        for formats_item_data in _formats:
            formats_item = Format.from_dict(formats_item_data)

            formats.append(formats_item)

        conversion_result = cls(
            anchor_points=anchor_points,
            file_size=file_size,
            formats=formats,
        )

        conversion_result.additional_properties = d
        return conversion_result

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
