from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_stencil_response_200_file import (
        GetConversionStencilResponse200File,
    )
    from ..models.get_conversion_stencil_response_200_ink import (
        GetConversionStencilResponse200Ink,
    )
    from ..models.get_conversion_stencil_response_200_sheet import (
        GetConversionStencilResponse200Sheet,
    )
    from ..models.get_conversion_stencil_response_200_sheets_item import (
        GetConversionStencilResponse200SheetsItem,
    )


T = TypeVar("T", bound="GetConversionStencilResponse200")


@_attrs_define
class GetConversionStencilResponse200:
    """
    Attributes:
        url (str): Served from the storage domain; valid for `expiresIn` seconds.
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
        bridges_url (None | str): The bridges alone, a picture in the same frame, to lay over the sheet's. `null` when
            it needs none. It lasts as long as `url`.
        islands (int): Inside pieces the cut would free.
        bridges (int): Bridges that hold them.
        removed (int): Inside pieces too small to hold: cut away with the drawing.
        file (GetConversionStencilResponse200File): What the file, and its picture, spans: the one sheet, or every sheet
            side by side.
        sheet (GetConversionStencilResponse200Sheet): One sheet: every sheet of a file is the same size.
        ink (GetConversionStencilResponse200Ink): What the sheet cuts, in the drawing's own frame at the size made: the
            sheet is this box with its margin round it.
        colors (list[list[str]]): What `inks` can cut or leave in this drawing, the darkest first: a flat color alone,
            or a gradient's colors together, since it is cut whole.
        cuts (list[str]): The colors this file cuts.
        sheets (list[GetConversionStencilResponse200SheetsItem]): With `layers`: each sheet in the order they are
            painted, the lightest first, with its own share of the counts above. Empty for one sheet.
    """

    url: str
    expires_in: int
    bridges_url: None | str
    islands: int
    bridges: int
    removed: int
    file: GetConversionStencilResponse200File
    sheet: GetConversionStencilResponse200Sheet
    ink: GetConversionStencilResponse200Ink
    colors: list[list[str]]
    cuts: list[str]
    sheets: list[GetConversionStencilResponse200SheetsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_in = self.expires_in

        bridges_url: None | str
        bridges_url = self.bridges_url

        islands = self.islands

        bridges = self.bridges

        removed = self.removed

        file = self.file.to_dict()

        sheet = self.sheet.to_dict()

        ink = self.ink.to_dict()

        colors = []
        for colors_item_data in self.colors:
            colors_item = colors_item_data

            colors.append(colors_item)

        cuts = self.cuts

        sheets = []
        for sheets_item_data in self.sheets:
            sheets_item = sheets_item_data.to_dict()
            sheets.append(sheets_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "expiresIn": expires_in,
                "bridgesUrl": bridges_url,
                "islands": islands,
                "bridges": bridges,
                "removed": removed,
                "file": file,
                "sheet": sheet,
                "ink": ink,
                "colors": colors,
                "cuts": cuts,
                "sheets": sheets,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_stencil_response_200_file import (
            GetConversionStencilResponse200File,
        )
        from ..models.get_conversion_stencil_response_200_ink import (
            GetConversionStencilResponse200Ink,
        )
        from ..models.get_conversion_stencil_response_200_sheet import (
            GetConversionStencilResponse200Sheet,
        )
        from ..models.get_conversion_stencil_response_200_sheets_item import (
            GetConversionStencilResponse200SheetsItem,
        )

        d = dict(src_dict)
        url = d.pop("url")

        expires_in = d.pop("expiresIn")

        def _parse_bridges_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        bridges_url = _parse_bridges_url(d.pop("bridgesUrl"))

        islands = d.pop("islands")

        bridges = d.pop("bridges")

        removed = d.pop("removed")

        file = GetConversionStencilResponse200File.from_dict(d.pop("file"))

        sheet = GetConversionStencilResponse200Sheet.from_dict(d.pop("sheet"))

        ink = GetConversionStencilResponse200Ink.from_dict(d.pop("ink"))

        colors = []
        _colors = d.pop("colors")
        for colors_item_data in _colors:
            colors_item = cast(list[str], colors_item_data)

            colors.append(colors_item)

        cuts = cast(list[str], d.pop("cuts"))

        sheets = []
        _sheets = d.pop("sheets")
        for sheets_item_data in _sheets:
            sheets_item = GetConversionStencilResponse200SheetsItem.from_dict(
                sheets_item_data
            )

            sheets.append(sheets_item)

        get_conversion_stencil_response_200 = cls(
            url=url,
            expires_in=expires_in,
            bridges_url=bridges_url,
            islands=islands,
            bridges=bridges,
            removed=removed,
            file=file,
            sheet=sheet,
            ink=ink,
            colors=colors,
            cuts=cuts,
            sheets=sheets,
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
