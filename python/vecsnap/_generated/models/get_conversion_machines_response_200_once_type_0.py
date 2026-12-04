from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="GetConversionMachinesResponse200OnceType0")


@_attrs_define
class GetConversionMachinesResponse200OnceType0:
    """
    Attributes:
        paths (int): Lines the pen draws: each a pen-down.
        closed (int): Of those, the ones that close on themselves.
        colours (int): Pens: one per color.
        tiny (int): Lines too short to draw cleanly.
    """

    paths: int
    closed: int
    colours: int
    tiny: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        paths = self.paths

        closed = self.closed

        colours = self.colours

        tiny = self.tiny

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "paths": paths,
                "closed": closed,
                "colours": colours,
                "tiny": tiny,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        paths = d.pop("paths")

        closed = d.pop("closed")

        colours = d.pop("colours")

        tiny = d.pop("tiny")

        get_conversion_machines_response_200_once_type_0 = cls(
            paths=paths,
            closed=closed,
            colours=colours,
            tiny=tiny,
        )

        get_conversion_machines_response_200_once_type_0.additional_properties = d
        return get_conversion_machines_response_200_once_type_0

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
