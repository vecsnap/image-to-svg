from typing import Literal

FormatProfile = Literal["design", "web"]

FORMAT_PROFILE_VALUES: set[FormatProfile] = {
    "design",
    "web",
}


def check_format_profile(value: str) -> FormatProfile:
    if value in FORMAT_PROFILE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {FORMAT_PROFILE_VALUES!r}"
    )
