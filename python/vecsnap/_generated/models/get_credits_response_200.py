from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.get_credits_response_200_tier import (
    GetCreditsResponse200Tier,
    check_get_credits_response_200_tier,
)

T = TypeVar("T", bound="GetCreditsResponse200")


@_attrs_define
class GetCreditsResponse200:
    """
    Attributes:
        balance (int):
        tier (GetCreditsResponse200Tier):
        unlock_cost (int):
        bought (bool): Whether this account ever paid, for a pack or a plan, a plan that has ended included. Until then
            every credit it holds is a free one.
    """

    balance: int
    tier: GetCreditsResponse200Tier
    unlock_cost: int
    bought: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        balance = self.balance

        tier: str = self.tier

        unlock_cost = self.unlock_cost

        bought = self.bought

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "balance": balance,
                "tier": tier,
                "unlockCost": unlock_cost,
                "bought": bought,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        balance = d.pop("balance")

        tier = check_get_credits_response_200_tier(d.pop("tier"))

        unlock_cost = d.pop("unlockCost")

        bought = d.pop("bought")

        get_credits_response_200 = cls(
            balance=balance,
            tier=tier,
            unlock_cost=unlock_cost,
            bought=bought,
        )

        get_credits_response_200.additional_properties = d
        return get_credits_response_200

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
