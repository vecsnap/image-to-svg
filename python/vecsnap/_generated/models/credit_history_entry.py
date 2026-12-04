from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.credit_history_entry_kind import (
    CreditHistoryEntryKind,
    check_credit_history_entry_kind,
)
from ..models.credit_history_entry_pocket import (
    CreditHistoryEntryPocket,
    check_credit_history_entry_pocket,
)

if TYPE_CHECKING:
    from ..models.credit_history_entry_subject_type_0 import (
        CreditHistoryEntrySubjectType0,
    )


T = TypeVar("T", bound="CreditHistoryEntry")


@_attrs_define
class CreditHistoryEntry:
    """One entry of the credit history: an entry of the ledger that moved the balance.

    Attributes:
        id (UUID): The ledger entry's id.
        at (datetime.datetime):
        kind (CreditHistoryEntryKind): What the entry meant: `welcome` (the sign-up grant), `purchase` (a pack),
            `purchase_refunded`, `plan` (a plan's monthly credits), `plan_refunded`, `expired` (a lapsed plan's credits),
            `unlock` (an image), `conversion` (a conversion paid in credits), `conversion_returned` (it did not finish),
            `credit_back`, `team` (added or taken back by our team).
        amount (int): Credits added (positive) or spent (negative).
        pocket (CreditHistoryEntryPocket): `plan`: a plan's credits, spent first; `kept`: credits that never expire.
        subject (CreditHistoryEntrySubjectType0 | None): What an unlock or a conversion was for: its name, and its
            library image when it still has one.
    """

    id: UUID
    at: datetime.datetime
    kind: CreditHistoryEntryKind
    amount: int
    pocket: CreditHistoryEntryPocket
    subject: CreditHistoryEntrySubjectType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.credit_history_entry_subject_type_0 import (
            CreditHistoryEntrySubjectType0,
        )

        id = str(self.id)

        at = self.at.isoformat()

        kind: str = self.kind

        amount = self.amount

        pocket: str = self.pocket

        subject: dict[str, Any] | None
        if isinstance(self.subject, CreditHistoryEntrySubjectType0):
            subject = self.subject.to_dict()
        else:
            subject = self.subject

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "at": at,
                "kind": kind,
                "amount": amount,
                "pocket": pocket,
                "subject": subject,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.credit_history_entry_subject_type_0 import (
            CreditHistoryEntrySubjectType0,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        at = datetime.datetime.fromisoformat(d.pop("at"))

        kind = check_credit_history_entry_kind(d.pop("kind"))

        amount = d.pop("amount")

        pocket = check_credit_history_entry_pocket(d.pop("pocket"))

        def _parse_subject(data: object) -> CreditHistoryEntrySubjectType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                subject_type_0 = CreditHistoryEntrySubjectType0.from_dict(data)

                return subject_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreditHistoryEntrySubjectType0 | None, data)

        subject = _parse_subject(d.pop("subject"))

        credit_history_entry = cls(
            id=id,
            at=at,
            kind=kind,
            amount=amount,
            pocket=pocket,
            subject=subject,
        )

        credit_history_entry.additional_properties = d
        return credit_history_entry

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
