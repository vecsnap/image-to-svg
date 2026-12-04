from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="UpdateConversionShareBody")


@_attrs_define
class UpdateConversionShareBody:
    """
    Attributes:
        show_original (bool):
    """

    show_original: bool

    def to_dict(self) -> dict[str, Any]:
        show_original = self.show_original

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "showOriginal": show_original,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        show_original = d.pop("showOriginal")

        update_conversion_share_body = cls(
            show_original=show_original,
        )

        return update_conversion_share_body
