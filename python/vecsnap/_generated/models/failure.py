from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.failure_reasons_type_0 import FailureReasonsType0


T = TypeVar("T", bound="Failure")


@_attrs_define
class Failure:
    """Why a failed or expired conversion ended.

    Attributes:
        code (str): Why it ended, an OPEN set (today image_unreadable, crop_outside_image, image_too_large,
            out_of_memory, timed_out, engine_updating, input_missing, storage_error, engine_error, svg_not_cleanable,
            svg_links_outside, pdf_not_readable, pdf_not_cleanable, ai_without_pdf_copy, nothing_drawn, not_started,
            no_result, account_deleted): show `message` for a code you do not know.
        message (str): One plain sentence, which says the credit came back when one was held.
        reference (str): What to quote to support.
        reasons (FailureReasonsType0 | None): What the file holds that its tool refused, each with how often (a Clean's
            `svg_not_cleanable`: "text": 2, "an image": 1, which the Redraw draws; either tool's `svg_links_outside`: what
            it links to in another file, which no tool fetches; an SVG's `nothing_drawn`: its invisible shapes). Null
            otherwise.
    """

    code: str
    message: str
    reference: str
    reasons: FailureReasonsType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.failure_reasons_type_0 import FailureReasonsType0

        code = self.code

        message = self.message

        reference = self.reference

        reasons: dict[str, Any] | None
        if isinstance(self.reasons, FailureReasonsType0):
            reasons = self.reasons.to_dict()
        else:
            reasons = self.reasons

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "message": message,
                "reference": reference,
                "reasons": reasons,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.failure_reasons_type_0 import FailureReasonsType0

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message")

        reference = d.pop("reference")

        def _parse_reasons(data: object) -> FailureReasonsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reasons_type_0 = FailureReasonsType0.from_dict(data)

                return reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FailureReasonsType0 | None, data)

        reasons = _parse_reasons(d.pop("reasons"))

        failure = cls(
            code=code,
            message=message,
            reference=reference,
            reasons=reasons,
        )

        failure.additional_properties = d
        return failure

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
