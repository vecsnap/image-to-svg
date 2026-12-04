from typing import Literal

CreateImageConversionBodyTool = Literal["clean", "redraw"]

CREATE_IMAGE_CONVERSION_BODY_TOOL_VALUES: set[CreateImageConversionBodyTool] = {
    "clean",
    "redraw",
}


def check_create_image_conversion_body_tool(
    value: str,
) -> CreateImageConversionBodyTool:
    if value in CREATE_IMAGE_CONVERSION_BODY_TOOL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_IMAGE_CONVERSION_BODY_TOOL_VALUES!r}"
    )
