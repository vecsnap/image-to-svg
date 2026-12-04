from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_share_response_200_share_type_0 import (
        GetConversionShareResponse200ShareType0,
    )


T = TypeVar("T", bound="GetConversionShareResponse200")


@_attrs_define
class GetConversionShareResponse200:
    """
    Attributes:
        share (GetConversionShareResponse200ShareType0 | None):
        turned_off (bool): No link is on and the last one was turned off by its owner.
        taken_down (bool): Our team took this result's link down after a report: it cannot be shared again (POST answers
            403 `share_taken_down`).
    """

    share: GetConversionShareResponse200ShareType0 | None
    turned_off: bool
    taken_down: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_conversion_share_response_200_share_type_0 import (
            GetConversionShareResponse200ShareType0,
        )

        share: dict[str, Any] | None
        if isinstance(self.share, GetConversionShareResponse200ShareType0):
            share = self.share.to_dict()
        else:
            share = self.share

        turned_off = self.turned_off

        taken_down = self.taken_down

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "share": share,
                "turnedOff": turned_off,
                "takenDown": taken_down,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_share_response_200_share_type_0 import (
            GetConversionShareResponse200ShareType0,
        )

        d = dict(src_dict)

        def _parse_share(
            data: object,
        ) -> GetConversionShareResponse200ShareType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                share_type_0 = GetConversionShareResponse200ShareType0.from_dict(data)

                return share_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionShareResponse200ShareType0 | None, data)

        share = _parse_share(d.pop("share"))

        turned_off = d.pop("turnedOff")

        taken_down = d.pop("takenDown")

        get_conversion_share_response_200 = cls(
            share=share,
            turned_off=turned_off,
            taken_down=taken_down,
        )

        get_conversion_share_response_200.additional_properties = d
        return get_conversion_share_response_200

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
