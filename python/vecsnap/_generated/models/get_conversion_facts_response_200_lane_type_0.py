from typing import Literal

GetConversionFactsResponse200LaneType0 = Literal["in", "photo"]

GET_CONVERSION_FACTS_RESPONSE_200_LANE_TYPE_0_VALUES: set[
    GetConversionFactsResponse200LaneType0
] = {
    "in",
    "photo",
}


def check_get_conversion_facts_response_200_lane_type_0(
    value: str,
) -> GetConversionFactsResponse200LaneType0:
    if value in GET_CONVERSION_FACTS_RESPONSE_200_LANE_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CONVERSION_FACTS_RESPONSE_200_LANE_TYPE_0_VALUES!r}"
    )
