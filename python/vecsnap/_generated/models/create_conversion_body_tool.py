from typing import Literal

CreateConversionBodyTool = Literal["clean", "redraw"]

CREATE_CONVERSION_BODY_TOOL_VALUES: set[CreateConversionBodyTool] = {
    "clean",
    "redraw",
}


def check_create_conversion_body_tool(value: str) -> CreateConversionBodyTool:
    if value in CREATE_CONVERSION_BODY_TOOL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_CONVERSION_BODY_TOOL_VALUES!r}"
    )
