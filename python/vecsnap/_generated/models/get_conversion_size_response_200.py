from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_size_response_200_dropped_type_0 import (
        GetConversionSizeResponse200DroppedType0,
    )
    from ..models.get_conversion_size_response_200_kept_type_0 import (
        GetConversionSizeResponse200KeptType0,
    )
    from ..models.get_conversion_size_response_200_none_type_0 import (
        GetConversionSizeResponse200NoneType0,
    )


T = TypeVar("T", bound="GetConversionSizeResponse200")


@_attrs_define
class GetConversionSizeResponse200:
    """
    Attributes:
        kept (GetConversionSizeResponse200KeptType0 | None): Under a format whose background is `kept`.
        dropped (GetConversionSizeResponse200DroppedType0 | None): Under a format whose background is `dropped`.
        none (GetConversionSizeResponse200NoneType0 | None): Under a format whose background is null (no ground
            detected).
    """

    kept: GetConversionSizeResponse200KeptType0 | None
    dropped: GetConversionSizeResponse200DroppedType0 | None
    none: GetConversionSizeResponse200NoneType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_conversion_size_response_200_dropped_type_0 import (
            GetConversionSizeResponse200DroppedType0,
        )
        from ..models.get_conversion_size_response_200_kept_type_0 import (
            GetConversionSizeResponse200KeptType0,
        )
        from ..models.get_conversion_size_response_200_none_type_0 import (
            GetConversionSizeResponse200NoneType0,
        )

        kept: dict[str, Any] | None
        if isinstance(self.kept, GetConversionSizeResponse200KeptType0):
            kept = self.kept.to_dict()
        else:
            kept = self.kept

        dropped: dict[str, Any] | None
        if isinstance(self.dropped, GetConversionSizeResponse200DroppedType0):
            dropped = self.dropped.to_dict()
        else:
            dropped = self.dropped

        none: dict[str, Any] | None
        if isinstance(self.none, GetConversionSizeResponse200NoneType0):
            none = self.none.to_dict()
        else:
            none = self.none

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kept": kept,
                "dropped": dropped,
                "none": none,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_size_response_200_dropped_type_0 import (
            GetConversionSizeResponse200DroppedType0,
        )
        from ..models.get_conversion_size_response_200_kept_type_0 import (
            GetConversionSizeResponse200KeptType0,
        )
        from ..models.get_conversion_size_response_200_none_type_0 import (
            GetConversionSizeResponse200NoneType0,
        )

        d = dict(src_dict)

        def _parse_kept(data: object) -> GetConversionSizeResponse200KeptType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                kept_type_0 = GetConversionSizeResponse200KeptType0.from_dict(data)

                return kept_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionSizeResponse200KeptType0 | None, data)

        kept = _parse_kept(d.pop("kept"))

        def _parse_dropped(
            data: object,
        ) -> GetConversionSizeResponse200DroppedType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dropped_type_0 = GetConversionSizeResponse200DroppedType0.from_dict(
                    data
                )

                return dropped_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionSizeResponse200DroppedType0 | None, data)

        dropped = _parse_dropped(d.pop("dropped"))

        def _parse_none(data: object) -> GetConversionSizeResponse200NoneType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                none_type_0 = GetConversionSizeResponse200NoneType0.from_dict(data)

                return none_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionSizeResponse200NoneType0 | None, data)

        none = _parse_none(d.pop("none"))

        get_conversion_size_response_200 = cls(
            kept=kept,
            dropped=dropped,
            none=none,
        )

        get_conversion_size_response_200.additional_properties = d
        return get_conversion_size_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
