from typing import Literal

CreditHistoryEntryKind = Literal[
    "conversion",
    "conversion_returned",
    "credit_back",
    "expired",
    "plan",
    "plan_refunded",
    "purchase",
    "purchase_refunded",
    "team",
    "unlock",
    "welcome",
]

CREDIT_HISTORY_ENTRY_KIND_VALUES: set[CreditHistoryEntryKind] = {
    "conversion",
    "conversion_returned",
    "credit_back",
    "expired",
    "plan",
    "plan_refunded",
    "purchase",
    "purchase_refunded",
    "team",
    "unlock",
    "welcome",
}


def check_credit_history_entry_kind(value: str) -> CreditHistoryEntryKind:
    if value in CREDIT_HISTORY_ENTRY_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_HISTORY_ENTRY_KIND_VALUES!r}"
    )
