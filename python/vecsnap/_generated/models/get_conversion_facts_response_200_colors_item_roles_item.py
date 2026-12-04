from typing import Literal

GetConversionFactsResponse200ColorsItemRolesItem = Literal[
    "background", "fill", "stop", "stroke"
]

GET_CONVERSION_FACTS_RESPONSE_200_COLORS_ITEM_ROLES_ITEM_VALUES: set[
    GetConversionFactsResponse200ColorsItemRolesItem
] = {
    "background",
    "fill",
    "stop",
    "stroke",
}


def check_get_conversion_facts_response_200_colors_item_roles_item(
    value: str,
) -> GetConversionFactsResponse200ColorsItemRolesItem:
    if value in GET_CONVERSION_FACTS_RESPONSE_200_COLORS_ITEM_ROLES_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CONVERSION_FACTS_RESPONSE_200_COLORS_ITEM_ROLES_ITEM_VALUES!r}"
    )
