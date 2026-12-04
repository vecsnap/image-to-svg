from typing import Literal

ListConversionsLive = Literal["false", "true"]

LIST_CONVERSIONS_LIVE_VALUES: set[ListConversionsLive] = {
    "false",
    "true",
}


def check_list_conversions_live(value: str) -> ListConversionsLive:
    if value in LIST_CONVERSIONS_LIVE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CONVERSIONS_LIVE_VALUES!r}"
    )
