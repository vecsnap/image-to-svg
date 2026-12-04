from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="GetLimitsResponse200")


@_attrs_define
class GetLimitsResponse200:
    """
    Attributes:
        active_at_once (int): How many may run at once; with `queue: true` the rest wait.
        daily_free (int): Free conversions a UTC day allows.
        used_today (int):
        resets_at (datetime.datetime): The next UTC midnight.
    """

    active_at_once: int
    daily_free: int
    used_today: int
    resets_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active_at_once = self.active_at_once

        daily_free = self.daily_free

        used_today = self.used_today

        resets_at = self.resets_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "activeAtOnce": active_at_once,
                "dailyFree": daily_free,
                "usedToday": used_today,
                "resetsAt": resets_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        active_at_once = d.pop("activeAtOnce")

        daily_free = d.pop("dailyFree")

        used_today = d.pop("usedToday")

        resets_at = datetime.datetime.fromisoformat(d.pop("resetsAt"))

        get_limits_response_200 = cls(
            active_at_once=active_at_once,
            daily_free=daily_free,
            used_today=used_today,
            resets_at=resets_at,
        )

        get_limits_response_200.additional_properties = d
        return get_limits_response_200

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
