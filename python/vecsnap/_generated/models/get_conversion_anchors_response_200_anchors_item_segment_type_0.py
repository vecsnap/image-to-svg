from typing import Literal

GetConversionAnchorsResponse200AnchorsItemSegmentType0 = Literal["arc", "curve", "line"]

GET_CONVERSION_ANCHORS_RESPONSE_200_ANCHORS_ITEM_SEGMENT_TYPE_0_VALUES: set[
    GetConversionAnchorsResponse200AnchorsItemSegmentType0
] = {
    "arc",
    "curve",
    "line",
}


def check_get_conversion_anchors_response_200_anchors_item_segment_type_0(
    value: str,
) -> GetConversionAnchorsResponse200AnchorsItemSegmentType0:
    if value in GET_CONVERSION_ANCHORS_RESPONSE_200_ANCHORS_ITEM_SEGMENT_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CONVERSION_ANCHORS_RESPONSE_200_ANCHORS_ITEM_SEGMENT_TYPE_0_VALUES!r}"
    )
