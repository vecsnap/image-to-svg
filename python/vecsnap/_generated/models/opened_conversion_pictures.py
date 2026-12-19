from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.picture import Picture


T = TypeVar("T", bound="OpenedConversionPictures")


@_attrs_define
class OpenedConversionPictures:
    """Its pictures, signed for the hour. Not checked in the store: one that does not load, or another background's, is
    asked of GET /conversions/{id}/preview and /original.

        Attributes:
            drawing (None | Picture): Its default web file's picture once it is `completed`; null before, and on every other
                ending.
            original (None | Picture): Its original's: the one kept with the result, or the upload while it runs, where a
                page can show it. Always null for a connected app: the original is the account's own.
    """

    drawing: None | Picture
    original: None | Picture
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.picture import Picture

        drawing: dict[str, Any] | None
        if isinstance(self.drawing, Picture):
            drawing = self.drawing.to_dict()
        else:
            drawing = self.drawing

        original: dict[str, Any] | None
        if isinstance(self.original, Picture):
            original = self.original.to_dict()
        else:
            original = self.original

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "drawing": drawing,
                "original": original,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.picture import Picture

        d = dict(src_dict)

        def _parse_drawing(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                drawing_type_0 = Picture.from_dict(data)

                return drawing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        drawing = _parse_drawing(d.pop("drawing"))

        def _parse_original(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                original_type_0 = Picture.from_dict(data)

                return original_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        original = _parse_original(d.pop("original"))

        opened_conversion_pictures = cls(
            drawing=drawing,
            original=original,
        )

        opened_conversion_pictures.additional_properties = d
        return opened_conversion_pictures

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
