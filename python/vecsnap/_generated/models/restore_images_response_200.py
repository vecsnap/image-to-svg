from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.restore_images_response_200_outcomes_item import (
        RestoreImagesResponse200OutcomesItem,
    )


T = TypeVar("T", bound="RestoreImagesResponse200")


@_attrs_define
class RestoreImagesResponse200:
    """
    Attributes:
        outcomes (list[RestoreImagesResponse200OutcomesItem]): Each image's outcome, in the order asked.
    """

    outcomes: list[RestoreImagesResponse200OutcomesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outcomes = []
        for outcomes_item_data in self.outcomes:
            outcomes_item = outcomes_item_data.to_dict()
            outcomes.append(outcomes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outcomes": outcomes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.restore_images_response_200_outcomes_item import (
            RestoreImagesResponse200OutcomesItem,
        )

        d = dict(src_dict)
        outcomes = []
        _outcomes = d.pop("outcomes")
        for outcomes_item_data in _outcomes:
            outcomes_item = RestoreImagesResponse200OutcomesItem.from_dict(
                outcomes_item_data
            )

            outcomes.append(outcomes_item)

        restore_images_response_200 = cls(
            outcomes=outcomes,
        )

        restore_images_response_200.additional_properties = d
        return restore_images_response_200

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
