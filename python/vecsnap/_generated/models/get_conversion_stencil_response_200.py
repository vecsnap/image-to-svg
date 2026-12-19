from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_stencil_response_200_ink import (
        GetConversionStencilResponse200Ink,
    )
    from ..models.get_conversion_stencil_response_200_sheet import (
        GetConversionStencilResponse200Sheet,
    )


T = TypeVar("T", bound="GetConversionStencilResponse200")


@_attrs_define
class GetConversionStencilResponse200:
    """
    Attributes:
        url (str): Served from the storage domain; valid for `expiresIn` seconds.
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
        islands (int): Inside pieces the cut would free.
        bridges (int): Bridges that hold them.
        removed (int): Inside pieces too small to hold: cut away with the drawing.
        sheet (GetConversionStencilResponse200Sheet):
        ink (GetConversionStencilResponse200Ink): What the sheet cuts, in the drawing's own frame at the size made: the
            sheet is this box with its margin round it.
    """

    url: str
    expires_in: int
    islands: int
    bridges: int
    removed: int
    sheet: GetConversionStencilResponse200Sheet
    ink: GetConversionStencilResponse200Ink
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_in = self.expires_in

        islands = self.islands

        bridges = self.bridges

        removed = self.removed

        sheet = self.sheet.to_dict()

        ink = self.ink.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "expiresIn": expires_in,
                "islands": islands,
                "bridges": bridges,
                "removed": removed,
                "sheet": sheet,
                "ink": ink,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_stencil_response_200_ink import (
            GetConversionStencilResponse200Ink,
        )
        from ..models.get_conversion_stencil_response_200_sheet import (
            GetConversionStencilResponse200Sheet,
        )

        d = dict(src_dict)
        url = d.pop("url")

        expires_in = d.pop("expiresIn")

        islands = d.pop("islands")

        bridges = d.pop("bridges")

        removed = d.pop("removed")

        sheet = GetConversionStencilResponse200Sheet.from_dict(d.pop("sheet"))

        ink = GetConversionStencilResponse200Ink.from_dict(d.pop("ink"))

        get_conversion_stencil_response_200 = cls(
            url=url,
            expires_in=expires_in,
            islands=islands,
            bridges=bridges,
            removed=removed,
            sheet=sheet,
            ink=ink,
        )

        get_conversion_stencil_response_200.additional_properties = d
        return get_conversion_stencil_response_200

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
