from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_machines_response_200_once_type_0 import (
        GetConversionMachinesResponse200OnceType0,
    )
    from ..models.get_conversion_machines_response_200_pen_type_0 import (
        GetConversionMachinesResponse200PenType0,
    )


T = TypeVar("T", bound="GetConversionMachinesResponse200")


@_attrs_define
class GetConversionMachinesResponse200:
    """
    Attributes:
        pen (GetConversionMachinesResponse200PenType0 | None): What a PEN draws (Cricut, a pen plotter): a few short
            stretches gone over twice, so it lifts less. Null for a version that is not single lines.
        once (GetConversionMachinesResponse200OnceType0 | None): The file drawn ONCE (laser scoring, a blade, CAD, CNC:
            `retrace=false` on the download): each stretch once. Null for a version that is not single lines.
    """

    pen: GetConversionMachinesResponse200PenType0 | None
    once: GetConversionMachinesResponse200OnceType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_conversion_machines_response_200_once_type_0 import (
            GetConversionMachinesResponse200OnceType0,
        )
        from ..models.get_conversion_machines_response_200_pen_type_0 import (
            GetConversionMachinesResponse200PenType0,
        )

        pen: dict[str, Any] | None
        if isinstance(self.pen, GetConversionMachinesResponse200PenType0):
            pen = self.pen.to_dict()
        else:
            pen = self.pen

        once: dict[str, Any] | None
        if isinstance(self.once, GetConversionMachinesResponse200OnceType0):
            once = self.once.to_dict()
        else:
            once = self.once

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pen": pen,
                "once": once,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_machines_response_200_once_type_0 import (
            GetConversionMachinesResponse200OnceType0,
        )
        from ..models.get_conversion_machines_response_200_pen_type_0 import (
            GetConversionMachinesResponse200PenType0,
        )

        d = dict(src_dict)

        def _parse_pen(data: object) -> GetConversionMachinesResponse200PenType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pen_type_0 = GetConversionMachinesResponse200PenType0.from_dict(data)

                return pen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionMachinesResponse200PenType0 | None, data)

        pen = _parse_pen(d.pop("pen"))

        def _parse_once(
            data: object,
        ) -> GetConversionMachinesResponse200OnceType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                once_type_0 = GetConversionMachinesResponse200OnceType0.from_dict(data)

                return once_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionMachinesResponse200OnceType0 | None, data)

        once = _parse_once(d.pop("once"))

        get_conversion_machines_response_200 = cls(
            pen=pen,
            once=once,
        )

        get_conversion_machines_response_200.additional_properties = d
        return get_conversion_machines_response_200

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
