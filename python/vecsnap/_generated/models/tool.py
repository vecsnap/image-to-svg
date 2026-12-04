from typing import Literal

Tool = Literal["clean", "redraw"]

TOOL_VALUES: set[Tool] = {
    "clean",
    "redraw",
}


def check_tool(value: str) -> Tool:
    if value in TOOL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TOOL_VALUES!r}")
