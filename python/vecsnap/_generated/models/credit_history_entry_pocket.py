from typing import Literal

CreditHistoryEntryPocket = Literal["kept", "plan"]

CREDIT_HISTORY_ENTRY_POCKET_VALUES: set[CreditHistoryEntryPocket] = {
    "kept",
    "plan",
}


def check_credit_history_entry_pocket(value: str) -> CreditHistoryEntryPocket:
    if value in CREDIT_HISTORY_ENTRY_POCKET_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_HISTORY_ENTRY_POCKET_VALUES!r}"
    )
