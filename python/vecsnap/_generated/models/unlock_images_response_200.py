from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="UnlockImagesResponse200")


@_attrs_define
class UnlockImagesResponse200:
    """
    Attributes:
        unlocked (list[UUID]): Every image asked: each unlocked now, by this call or before it.
        spent (int): What THIS call spent: the cost of the images it unlocked.
    """

    unlocked: list[UUID]
    spent: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unlocked = []
        for unlocked_item_data in self.unlocked:
            unlocked_item = str(unlocked_item_data)
            unlocked.append(unlocked_item)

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
        unlocked = []
        _unlocked = d.pop("unlocked")
        for unlocked_item_data in _unlocked:
            unlocked_item = UUID(unlocked_item_data)

            unlocked.append(unlocked_item)

        spent = d.pop("spent")

        unlock_images_response_200 = cls(
            unlocked=unlocked,
            spent=spent,
        )

        unlock_images_response_200.additional_properties = d
        return unlock_images_response_200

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
