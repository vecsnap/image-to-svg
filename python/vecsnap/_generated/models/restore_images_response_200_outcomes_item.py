from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.restore_images_response_200_outcomes_item_outcome import (
    RestoreImagesResponse200OutcomesItemOutcome,
    check_restore_images_response_200_outcomes_item_outcome,
)

T = TypeVar("T", bound="RestoreImagesResponse200OutcomesItem")


@_attrs_define
class RestoreImagesResponse200OutcomesItem:
    """
    Attributes:
        id (UUID):
        outcome (RestoreImagesResponse200OutcomesItemOutcome):
    """

    id: UUID
    outcome: RestoreImagesResponse200OutcomesItemOutcome
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        outcome: str = self.outcome

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "outcome": outcome,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        outcome = check_restore_images_response_200_outcomes_item_outcome(
            d.pop("outcome")
        )

        restore_images_response_200_outcomes_item = cls(
            id=id,
            outcome=outcome,
        )

        restore_images_response_200_outcomes_item.additional_properties = d
        return restore_images_response_200_outcomes_item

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
