from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="LiftConversionShapeResponse200")


@_attrs_define
class LiftConversionShapeResponse200:
    """
    Attributes:
        without (str): The file without the shape.
        alone (str): The shape alone, transparent around it.
        expires_in (int): Seconds the URL stays valid. Ask again for a fresh one.
    """

    without: str
    alone: str
    expires_in: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        without = self.without

        alone = self.alone

        expires_in = self.expires_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "without": without,
                "alone": alone,
                "expiresIn": expires_in,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        without = d.pop("without")

        alone = d.pop("alone")

        expires_in = d.pop("expiresIn")

        lift_conversion_shape_response_200 = cls(
            without=without,
            alone=alone,
            expires_in=expires_in,
        )

        lift_conversion_shape_response_200.additional_properties = d
        return lift_conversion_shape_response_200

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
