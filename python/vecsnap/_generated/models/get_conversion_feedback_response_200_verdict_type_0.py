from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.get_conversion_feedback_response_200_verdict_type_0_named_item import (
    GetConversionFeedbackResponse200VerdictType0NamedItem,
    check_get_conversion_feedback_response_200_verdict_type_0_named_item,
)
from ..models.get_conversion_feedback_response_200_verdict_type_0_reasons_item import (
    GetConversionFeedbackResponse200VerdictType0ReasonsItem,
    check_get_conversion_feedback_response_200_verdict_type_0_reasons_item,
)
from ..models.get_conversion_feedback_response_200_verdict_type_0_vote import (
    GetConversionFeedbackResponse200VerdictType0Vote,
    check_get_conversion_feedback_response_200_verdict_type_0_vote,
)

T = TypeVar("T", bound="GetConversionFeedbackResponse200VerdictType0")


@_attrs_define
class GetConversionFeedbackResponse200VerdictType0:
    """
    Attributes:
        vote (GetConversionFeedbackResponse200VerdictType0Vote):
        reasons (list[GetConversionFeedbackResponse200VerdictType0ReasonsItem]): The reasons the first version of this
            API listed; `named` holds every one.
        named (list[GetConversionFeedbackResponse200VerdictType0NamedItem]): Every reason the person named.
        note (None | str):
        share_image (bool): The person's consent for the team to look at THIS image to fix it, never a consent to
            anything else.
        look_wanted (bool): The person asked us to look at this result and answer by email.
        updated_at (datetime.datetime):
    """

    vote: GetConversionFeedbackResponse200VerdictType0Vote
    reasons: list[GetConversionFeedbackResponse200VerdictType0ReasonsItem]
    named: list[GetConversionFeedbackResponse200VerdictType0NamedItem]
    note: None | str
    share_image: bool
    look_wanted: bool
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vote: str = self.vote

        reasons = []
        for reasons_item_data in self.reasons:
            reasons_item: str = reasons_item_data
            reasons.append(reasons_item)

        named = []
        for named_item_data in self.named:
            named_item: str = named_item_data
            named.append(named_item)

        note: None | str
        note = self.note

        share_image = self.share_image

        look_wanted = self.look_wanted

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vote": vote,
                "reasons": reasons,
                "named": named,
                "note": note,
                "shareImage": share_image,
                "lookWanted": look_wanted,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vote = check_get_conversion_feedback_response_200_verdict_type_0_vote(
            d.pop("vote")
        )

        reasons = []
        _reasons = d.pop("reasons")
        for reasons_item_data in _reasons:
            reasons_item = (
                check_get_conversion_feedback_response_200_verdict_type_0_reasons_item(
                    reasons_item_data
                )
            )

            reasons.append(reasons_item)

        named = []
        _named = d.pop("named")
        for named_item_data in _named:
            named_item = (
                check_get_conversion_feedback_response_200_verdict_type_0_named_item(
                    named_item_data
                )
            )

            named.append(named_item)

        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))

        share_image = d.pop("shareImage")

        look_wanted = d.pop("lookWanted")

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        get_conversion_feedback_response_200_verdict_type_0 = cls(
            vote=vote,
            reasons=reasons,
            named=named,
            note=note,
            share_image=share_image,
            look_wanted=look_wanted,
            updated_at=updated_at,
        )

        get_conversion_feedback_response_200_verdict_type_0.additional_properties = d
        return get_conversion_feedback_response_200_verdict_type_0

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
