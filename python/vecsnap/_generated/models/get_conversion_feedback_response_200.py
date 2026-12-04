from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_conversion_feedback_response_200_verdict_type_0 import (
        GetConversionFeedbackResponse200VerdictType0,
    )


T = TypeVar("T", bound="GetConversionFeedbackResponse200")


@_attrs_define
class GetConversionFeedbackResponse200:
    """
    Attributes:
        verdict (GetConversionFeedbackResponse200VerdictType0 | None):
    """

    verdict: GetConversionFeedbackResponse200VerdictType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_conversion_feedback_response_200_verdict_type_0 import (
            GetConversionFeedbackResponse200VerdictType0,
        )

        verdict: dict[str, Any] | None
        if isinstance(self.verdict, GetConversionFeedbackResponse200VerdictType0):
            verdict = self.verdict.to_dict()
        else:
            verdict = self.verdict

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "verdict": verdict,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_feedback_response_200_verdict_type_0 import (
            GetConversionFeedbackResponse200VerdictType0,
        )

        d = dict(src_dict)

        def _parse_verdict(
            data: object,
        ) -> GetConversionFeedbackResponse200VerdictType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                verdict_type_0 = GetConversionFeedbackResponse200VerdictType0.from_dict(
                    data
                )

                return verdict_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionFeedbackResponse200VerdictType0 | None, data)

        verdict = _parse_verdict(d.pop("verdict"))

        get_conversion_feedback_response_200 = cls(
            verdict=verdict,
        )

        get_conversion_feedback_response_200.additional_properties = d
        return get_conversion_feedback_response_200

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
