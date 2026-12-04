from typing import Literal

GetCreditsResponse200Tier = Literal["free", "paid"]

GET_CREDITS_RESPONSE_200_TIER_VALUES: set[GetCreditsResponse200Tier] = {
    "free",
    "paid",
}


def check_get_credits_response_200_tier(value: str) -> GetCreditsResponse200Tier:
    if value in GET_CREDITS_RESPONSE_200_TIER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CREDITS_RESPONSE_200_TIER_VALUES!r}"
    )
