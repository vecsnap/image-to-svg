from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.preview_conversion_response_200_plot import (
        PreviewConversionResponse200Plot,
    )


T = TypeVar("T", bound="PreviewConversionResponse200")


@_attrs_define
class PreviewConversionResponse200:
    """
    Attributes:
        url (str): Served from the storage domain; valid for `expiresIn` seconds.
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
        plot (PreviewConversionResponse200Plot | Unset): With `layer=plot` and `variant`: the figures of the drawing the
            URL shows.
    """

    url: str
    expires_in: int
    plot: PreviewConversionResponse200Plot | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_in = self.expires_in

        plot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plot, Unset):
            plot = self.plot.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "expiresIn": expires_in,
            }
        )
        if plot is not UNSET:
            field_dict["plot"] = plot

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.preview_conversion_response_200_plot import (
            PreviewConversionResponse200Plot,
        )

        d = dict(src_dict)
        url = d.pop("url")

        expires_in = d.pop("expiresIn")

        _plot = d.pop("plot", UNSET)
        plot: PreviewConversionResponse200Plot | Unset
        if isinstance(_plot, Unset):
            plot = UNSET
        else:
            plot = PreviewConversionResponse200Plot.from_dict(_plot)

        preview_conversion_response_200 = cls(
            url=url,
            expires_in=expires_in,
            plot=plot,
        )

        preview_conversion_response_200.additional_properties = d
        return preview_conversion_response_200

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
