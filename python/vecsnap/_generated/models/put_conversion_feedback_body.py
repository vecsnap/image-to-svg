from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.put_conversion_feedback_body_reasons_item import (
    PutConversionFeedbackBodyReasonsItem,
    check_put_conversion_feedback_body_reasons_item,
)
from ..models.put_conversion_feedback_body_vote import (
    PutConversionFeedbackBodyVote,
    check_put_conversion_feedback_body_vote,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PutConversionFeedbackBody")


@_attrs_define
class PutConversionFeedbackBody:
    """
    Attributes:
        vote (PutConversionFeedbackBodyVote):
        reasons (list[PutConversionFeedbackBodyReasonsItem] | Unset): Only with a thumb down.
        note (None | str | Unset):
        share_image (bool | Unset):  Default: False.
        look_wanted (bool | Unset): Only with a thumb down. Default: False.
    """

    vote: PutConversionFeedbackBodyVote
    reasons: list[PutConversionFeedbackBodyReasonsItem] | Unset = UNSET
    note: None | str | Unset = UNSET
    share_image: bool | Unset = False
    look_wanted: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        vote: str = self.vote

        reasons: list[str] | Unset = UNSET
        if not isinstance(self.reasons, Unset):
            reasons = []
            for reasons_item_data in self.reasons:
                reasons_item: str = reasons_item_data
                reasons.append(reasons_item)

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        share_image = self.share_image

        look_wanted = self.look_wanted

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "vote": vote,
            }
        )
        if reasons is not UNSET:
            field_dict["reasons"] = reasons
        if note is not UNSET:
            field_dict["note"] = note
        if share_image is not UNSET:
            field_dict["shareImage"] = share_image
        if look_wanted is not UNSET:
            field_dict["lookWanted"] = look_wanted

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vote = check_put_conversion_feedback_body_vote(d.pop("vote"))

        _reasons = d.pop("reasons", UNSET)
        reasons: list[PutConversionFeedbackBodyReasonsItem] | Unset = UNSET
        if _reasons is not UNSET:
            reasons = []
            for reasons_item_data in _reasons:
                reasons_item = check_put_conversion_feedback_body_reasons_item(
                    reasons_item_data
                )

                reasons.append(reasons_item)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        share_image = d.pop("shareImage", UNSET)

        look_wanted = d.pop("lookWanted", UNSET)

        put_conversion_feedback_body = cls(
            vote=vote,
            reasons=reasons,
            note=note,
            share_image=share_image,
            look_wanted=look_wanted,
        )

        return put_conversion_feedback_body
