from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.format_background_type_0 import (
    FormatBackgroundType0,
    check_format_background_type_0,
)
from ..models.format_profile import FormatProfile, check_format_profile
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.edge_color import EdgeColor


T = TypeVar("T", bound="Format")


@_attrs_define
class Format:
    """A file a completed conversion offers.

    Attributes:
        id (str): Its name in `GET …/download?format=<id>`: `web`, `design`, `web-transparent`…
        profile (FormatProfile): Who it is for: `web` (code, small) or `design` (named layers for an editor).
        background (FormatBackgroundType0 | None): Whether the image's ground is `kept` or `dropped`; null when none was
            found.
        current_color (bool): A one-ink web file painted `currentColor`, so it follows the text color around it.
        editable_text (bool): A design file whose recognized words are editable `<text>` (id `<file>-text`). An editor
            shows them as type only when their font is installed; the file without it keeps them as outlines.
        fonts (list[str]): The fonts an `editableText` file needs installed, each by its full name (`Montserrat
            SemiBold`), all free. Empty for every other file, and for a conversion made before 2026-12-11.
        bytes_ (int): The file's size in bytes.
        default (bool): The profile's file, as the engine decided it. Exactly one per profile.
        edge (list[EdgeColor] | Unset): The colors a transparent drawing meets the page with, each with its share of the
            drawing's edge (0 to 1), the largest first: white here means it needs a dark page to be seen. Empty when nothing
            of it is clear. Absent where it was not read: a file with no picture, a conversion made before 2026-12-29.
    """

    id: str
    profile: FormatProfile
    background: FormatBackgroundType0 | None
    current_color: bool
    editable_text: bool
    fonts: list[str]
    bytes_: int
    default: bool
    edge: list[EdgeColor] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        profile: str = self.profile

        background: None | str
        if isinstance(self.background, str):
            background = self.background
        else:
            background = self.background

        current_color = self.current_color

        editable_text = self.editable_text

        fonts = self.fonts

        bytes_ = self.bytes_

        default = self.default

        edge: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.edge, Unset):
            edge = []
            for edge_item_data in self.edge:
                edge_item = edge_item_data.to_dict()
                edge.append(edge_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "profile": profile,
                "background": background,
                "currentColor": current_color,
                "editableText": editable_text,
                "fonts": fonts,
                "bytes": bytes_,
                "default": default,
            }
        )
        if edge is not UNSET:
            field_dict["edge"] = edge

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.edge_color import EdgeColor

        d = dict(src_dict)
        id = d.pop("id")

        profile = check_format_profile(d.pop("profile"))

        def _parse_background(data: object) -> FormatBackgroundType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                background_type_0 = check_format_background_type_0(data)

                return background_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FormatBackgroundType0 | None, data)

        background = _parse_background(d.pop("background"))

        current_color = d.pop("currentColor")

        editable_text = d.pop("editableText")

        fonts = cast(list[str], d.pop("fonts"))

        bytes_ = d.pop("bytes")

        default = d.pop("default")

        _edge = d.pop("edge", UNSET)
        edge: list[EdgeColor] | Unset = UNSET
        if _edge is not UNSET:
            edge = []
            for edge_item_data in _edge:
                edge_item = EdgeColor.from_dict(edge_item_data)

                edge.append(edge_item)

        format_ = cls(
            id=id,
            profile=profile,
            background=background,
            current_color=current_color,
            editable_text=editable_text,
            fonts=fonts,
            bytes_=bytes_,
            default=default,
            edge=edge,
        )

        format_.additional_properties = d
        return format_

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
