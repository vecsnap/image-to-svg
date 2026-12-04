from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="UnlockConversionResponse200")


@_attrs_define
class UnlockConversionResponse200:
    """
    Attributes:
        unlocked (bool):
        spent (int): What THIS call spent: 1 or 0.
    """

    unlocked: bool
    spent: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unlocked = self.unlocked

        spent = self.spent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unlocked": unlocked,
                "spent": spent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        unlocked = d.pop("unlocked")

        spent = d.pop("spent")

        unlock_conversion_response_200 = cls(
            unlocked=unlocked,
            spent=spent,
        )

        unlock_conversion_response_200.additional_properties = d
        return unlock_conversion_response_200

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
