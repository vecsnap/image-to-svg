from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.put_conversion_feedback_response_200_credit_back import (
    PutConversionFeedbackResponse200CreditBack,
    check_put_conversion_feedback_response_200_credit_back,
)

if TYPE_CHECKING:
    from ..models.put_conversion_feedback_response_200_credits_back import (
        PutConversionFeedbackResponse200CreditsBack,
    )
    from ..models.put_conversion_feedback_response_200_verdict import (
        PutConversionFeedbackResponse200Verdict,
    )


T = TypeVar("T", bound="PutConversionFeedbackResponse200")


@_attrs_define
class PutConversionFeedbackResponse200:
    """
    Attributes:
        verdict (PutConversionFeedbackResponse200Verdict):
        credit_back (PutConversionFeedbackResponse200CreditBack):
        credits_back (PutConversionFeedbackResponse200CreditsBack): How many this account has had back this way, and the
            most it may.
    """

    verdict: PutConversionFeedbackResponse200Verdict
    credit_back: PutConversionFeedbackResponse200CreditBack
    credits_back: PutConversionFeedbackResponse200CreditsBack
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        verdict = self.verdict.to_dict()

        credit_back: str = self.credit_back

        credits_back = self.credits_back.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "verdict": verdict,
                "creditBack": credit_back,
                "creditsBack": credits_back,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.put_conversion_feedback_response_200_credits_back import (
            PutConversionFeedbackResponse200CreditsBack,
        )
        from ..models.put_conversion_feedback_response_200_verdict import (
            PutConversionFeedbackResponse200Verdict,
        )

        d = dict(src_dict)
        verdict = PutConversionFeedbackResponse200Verdict.from_dict(d.pop("verdict"))

        credit_back = check_put_conversion_feedback_response_200_credit_back(
            d.pop("creditBack")
        )

        credits_back = PutConversionFeedbackResponse200CreditsBack.from_dict(
            d.pop("creditsBack")
        )

        put_conversion_feedback_response_200 = cls(
            verdict=verdict,
            credit_back=credit_back,
            credits_back=credits_back,
        )

        put_conversion_feedback_response_200.additional_properties = d
        return put_conversion_feedback_response_200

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
