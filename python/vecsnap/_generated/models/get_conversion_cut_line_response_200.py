from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="GetConversionCutLineResponse200")


@_attrs_define
class GetConversionCutLineResponse200:
    """
    Attributes:
        url (str): Served from the storage domain; valid for `expiresIn` seconds.
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
        width (float): The sticker's width as drawn, in mm, its border in.
        height (float): Its height as drawn, in mm.
        past (bool): The border runs past the picture, so the result's own pictures stop it there; the PDF's page grows
            to hold it.
        pdf (bool): The print-and-cut PDF can hold the whole line. `false` where the border runs past the picture and a
            later edit keeps the picture from growing round it; the SVG and the DXF always hold it.
    """

    url: str
    expires_in: int
    width: float
    height: float
    past: bool
    pdf: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_in = self.expires_in

        width = self.width

        height = self.height

        past = self.past

        pdf = self.pdf

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "expiresIn": expires_in,
                "width": width,
                "height": height,
                "past": past,
                "pdf": pdf,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        url = d.pop("url")

        expires_in = d.pop("expiresIn")

        width = d.pop("width")

        height = d.pop("height")

        past = d.pop("past")

        pdf = d.pop("pdf")

        get_conversion_cut_line_response_200 = cls(
            url=url,
            expires_in=expires_in,
            width=width,
            height=height,
            past=past,
            pdf=pdf,
        )

        get_conversion_cut_line_response_200.additional_properties = d
        return get_conversion_cut_line_response_200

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
